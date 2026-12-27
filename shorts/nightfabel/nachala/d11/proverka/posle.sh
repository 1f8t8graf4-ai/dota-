#!/bin/bash
# ждёт последний кадр чистовой очереди и пускает сглаживание
cd $(dirname "$0")
while [ "$(ls F | grep -c '^[0-9]\{5\}\.jpg$')" -lt 3053 ]; do sleep 2; done
pkill -f "bash ochered.sh"
exec bash polir.sh 4 pol_b.txt FB
