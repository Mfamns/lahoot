#!/usr/bin/env bash
# بوابة نشر: بترفض أي عدد من غير صوت أو من غير سينك أو بفرق مدة أكبر من ٣ ثواني.
set -u
cd "$(dirname "$0")"
fail=0
printf "%-6s %-10s %-12s %-12s %-8s %s\n" "العدد" "الصوت" "مدة الملف" "آخر السينك" "الفرق" "الحكم"
for n in 01 02 03 04 05 06 07 08 09; do
  page="read-$n.html"; sync="issues/issue-$n-sync.json"
  verdict="ناجح"; reason=""
  if [ ! -f "$page" ]; then verdict="راسب"; reason="مفيش صفحة"; fi
  src=""
  if [ -f "$page" ]; then src=$(grep -o 'src="[^"]*\.mp3[^"]*"' "$page" | head -1 | sed 's/src="//;s/"$//'); fi
  if [ -z "$src" ]; then verdict="راسب"; reason="مفيش <audio>"; fi
  f="${src%%\?*}"
  dur="—"; if [ -n "$f" ] && [ -f "$f" ]; then dur=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$f" 2>/dev/null); fi
  sd="—"
  if [ -f "$sync" ]; then sd=$(python3 -c "import json,sys;d=json.load(open('$sync'));print(max([g.get('end') or 0 for g in d['segments']]))" 2>/dev/null); else verdict="راسب"; reason="${reason:+$reason و}مفيش sync"; fi
  diff="—"
  if [ "$dur" != "—" ] && [ "$sd" != "—" ]; then
    diff=$(python3 -c "print(round($dur-float('$sd'),1))")
    big=$(python3 -c "print(1 if abs($dur-float('$sd'))>3 else 0)")
    if [ "$big" = "1" ]; then verdict="راسب"; reason="فرق المدة أكبر من ٣ ثواني"; fi
  fi
  printf "%-6s %-10s %-12s %-12s %-8s %s %s\n" "$n" "${f:-—}" "${dur}" "${sd}" "${diff}" "$verdict" "$reason"
  [ "$verdict" = "راسب" ] && fail=1
done
echo "— فحص نبرة المتكلمين (Pitch):"
for n in 01 02 03 04 05 06 07 08 09; do
  python3 tools/pitch-check.py --issue "$n" || fail=1
done
echo
if [ "$fail" = "1" ]; then echo "النتيجة: في أعداد راسبة — ممنوع النشر لحد ما تتصلح."; exit 1; else echo "النتيجة: كل الأعداد عدّت."; fi
