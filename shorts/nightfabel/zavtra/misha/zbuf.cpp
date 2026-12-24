// Z-buffer for the drawn 2.5D people: which surface is visible in each pixel,
// its normal and its position on the body. Larger z is closer to the camera.
#include <cmath>
#include <algorithm>

extern "C" void zr(int w, int h, int n, const float *P, const float *A, const int *ids,
                   float *depth, int *idb, float *attr, int na) {
    for (int k = 0; k < n; k++) {
        const float *a = P + 9 * k, *b = a + 3, *c = a + 6;
        float d = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
        if (std::fabs(d) < 1e-9f) continue;
        int x0 = std::max(0, (int)std::floor(std::min({a[0], b[0], c[0]})));
        int x1 = std::min(w - 1, (int)std::ceil(std::max({a[0], b[0], c[0]})));
        int y0 = std::max(0, (int)std::floor(std::min({a[1], b[1], c[1]})));
        int y1 = std::min(h - 1, (int)std::ceil(std::max({a[1], b[1], c[1]})));
        const float *at = A ? A + 3 * na * k : nullptr;
        for (int y = y0; y <= y1; y++) {
            float py = y + .5f;
            for (int x = x0; x <= x1; x++) {
                float px = x + .5f;
                float u = ((px - a[0]) * (c[1] - a[1]) - (py - a[1]) * (c[0] - a[0])) / d;
                float v = ((b[0] - a[0]) * (py - a[1]) - (b[1] - a[1]) * (px - a[0])) / d;
                if (u < -1e-5f || v < -1e-5f || u + v > 1.00001f) continue;
                float z = a[2] + u * (b[2] - a[2]) + v * (c[2] - a[2]);
                int pos = y * w + x;
                if (z <= depth[pos]) continue;
                depth[pos] = z;
                if (idb) idb[pos] = ids[k];
                if (at)
                    for (int j = 0; j < na; j++)
                        attr[pos * na + j] = at[j] + u * (at[na + j] - at[j]) + v * (at[2 * na + j] - at[j]);
            }
        }
    }
}
