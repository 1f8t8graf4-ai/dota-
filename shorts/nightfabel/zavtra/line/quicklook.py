"""Export the resting phone grip for inspection in iOS Quick Look."""

import sys
import tempfile
from pathlib import Path
import numpy as np


def save_mesh(path):
    from relief import get_model, camera

    v, f = get_model(0, 0, True)
    # Match the shot and flip its downward Y axis for USD.
    m = np.diag([1.0, -1.0, 1.0]) @ camera(0, 0)
    pts = ((v[:, :3] - [4, 49, 6]) @ m.T * 0.112).astype("f")
    normals = (v[:, 3:6] @ m.T).astype("f")
    np.savez(path, points=pts, normals=normals, mat=v[:, 6].astype("i"), faces=f)


def package(path):
    from pxr import Sdf, Usd, UsdGeom, UsdShade, UsdUtils, Vt, Gf

    output = Path("Vadim-Hand.usdz").resolve()
    data = np.load(path, allow_pickle=False)
    pts, n, mat, faces = (data[key] for key in ("points", "normals", "mat", "faces"))
    palette = [
        ("Hand", "e5a078", 0.62, 0),
        ("Nails", "efb494", 0.42, 0),
        ("Phone", "1f3043", 0.32, 0.2),
        ("Rail", "9ca9b9", 0.28, 0.72),
        ("Lens", "111925", 0.18, 0.25),
        ("Glint", "76b7e5", 0.14, 0),
        ("Flash", "f0cf97", 0.3, 0),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        usdc = str(Path(tmp) / "Grip.usdc")
        stage = Usd.Stage.CreateNew(usdc)
        UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)
        UsdGeom.SetStageMetersPerUnit(stage, 0.01)
        root = UsdGeom.Xform.Define(stage, "/Grip")
        stage.SetDefaultPrim(root.GetPrim())
        UsdGeom.Scope.Define(stage, "/Grip/Looks")
        for k, (name, hexcode, rough, metal) in enumerate(palette):
            f = faces[mat[faces[:, 0]] == k].copy()
            assert np.all(mat[f] == k)
            # Check winding per triangle, including the reversed rear glass.
            a, b, c = pts[f].transpose(1, 0, 2)
            dot = np.sum(np.cross(b - a, c - a) * n[f].mean(axis=1), axis=1)
            f[dot < 0] = f[dot < 0, ::-1]
            ids, idx = np.unique(f[np.abs(dot) > 1e-10].ravel(), return_inverse=True)
            xyz = Vt.Vec3fArray.FromNumpy(pts[ids])
            mesh = UsdGeom.Mesh.Define(stage, "/Grip/" + name)
            mesh.CreatePointsAttr(xyz)
            mesh.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(idx.astype("i")))
            mesh.CreateFaceVertexCountsAttr(
                Vt.IntArray.FromNumpy(np.full(len(idx) // 3, 3, "i"))
            )
            mesh.CreateNormalsAttr(Vt.Vec3fArray.FromNumpy(n[ids]))
            mesh.SetNormalsInterpolation(UsdGeom.Tokens.vertex)
            mesh.CreateSubdivisionSchemeAttr("none")
            mesh.CreateExtentAttr(UsdGeom.PointBased.ComputeExtent(xyz))
            look = UsdShade.Material.Define(stage, "/Grip/Looks/" + name)
            shader = UsdShade.Shader.Define(
                stage, look.GetPath().AppendChild("Surface")
            )
            shader.CreateIdAttr("UsdPreviewSurface")
            color = Gf.Vec3f(*[(x / 255) ** 2.2 for x in bytes.fromhex(hexcode)])
            shader.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).Set(color)
            shader.CreateInput("roughness", Sdf.ValueTypeNames.Float).Set(rough)
            shader.CreateInput("metallic", Sdf.ValueTypeNames.Float).Set(metal)
            look.CreateSurfaceOutput().ConnectToSource(
                shader.ConnectableAPI(), "surface"
            )
            UsdShade.MaterialBindingAPI.Apply(mesh.GetPrim()).Bind(look)
        stage.GetRootLayer().Save()
        assert UsdUtils.CreateNewARKitUsdzPackage(Sdf.AssetPath(usdc), str(output))
    test = Usd.Stage.Open(str(output))
    meshes = [UsdGeom.Mesh(p) for p in test.Traverse() if p.IsA(UsdGeom.Mesh)]
    assert len(meshes) == len(palette)
    for mesh in meshes:
        assert UsdShade.MaterialBindingAPI(mesh.GetPrim()).ComputeBoundMaterial()[0]
        assert mesh.GetPointsAttr().Get() and mesh.GetFaceVertexIndicesAttr().Get()
    print(output, len(meshes), "meshes", output.stat().st_size, "bytes")


if __name__ == "__main__":
    {"mesh": save_mesh, "package": package}[sys.argv[1]](sys.argv[2])
