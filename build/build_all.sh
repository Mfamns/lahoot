#!/bin/bash
# بناء عدد لُوجُوس كامل + بوّابة النشر. الاستخدام: bash build/build_all.sh [رقم العدد]
set -e
cd /tmp/lahoot
N="${1:-9}"
echo "== بناء العدد $N"
bash build/build9.sh
echo "== بوّابة النشر (محلي قبل الرفع)"
python3 build/publish_gate.py "$N" --local
echo "== بعد الرفع: python3 build/publish_gate.py $N   (بيتحقق من الصوت لايف)"
