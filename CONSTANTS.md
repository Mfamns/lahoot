# ثوابت لُوجُوس — LOGOS CONSTANTS

> ملف مرجعي إلزامي. البناء والمراجعة والنشر يمشون على اللي هنا، مش على ذاكرة حد.
> Mandatory reference. Builds, reviews and publishing follow this file, not anyone's memory.
> آخر تحديث: ٢ يناير ٢٠٢٧

## ١. الصوت والحوار — Audio and dialogue
- كل عدد فيه حوار له متكلمين، ولكل متكلم صوت ثابت:
  - **جُمل مريم بصوت بنت.** / **Mary's lines are voiced by a female voice.**
  - **جُمل الراوي بصوت Puck.** / **The narrator's lines are voiced by Puck.**
- الصوت يتولد من مقاطع كل متكلم لوحده، وبعدين يتركّب في مسار واحد لكل عدد.
  / **Audio is generated per speaker separately, then assembled into one track per issue.**
- أسماء المتكلمين (مريم / الراوي) **متنطقش في الصوت خالص**.
  / **Speaker labels (Mary / Narrator) are never spoken in the audio.**
- **صوت مريم: أنثوي رقيق ناعم، عصري، عامي مصري — أنعم وأكثر أنوثة من Leda. مش فصحى ومش صوت طفلة.**
  / **Mary's voice: feminine, soft and gentle, modern, Egyptian colloquial — softer and more feminine than Leda. Not formal Arabic, and not a child's voice.**
  - الصوت المختار: **لم يُحدَّد بعد** (يتحدد بعد نص الليل ويتكتب هنا، ويتقفل عليه ومايتغيرش بعده). / **Chosen voice: not set yet** (recorded here once locked, then never changed).
- السينك يتولد من **الصوت النهائي بعد التركيب**، مش من نص ولا من نسخة صوت قديمة.
  / **The sync file is generated from the final assembled audio, never from text or an older audio version.**

- **ملفات بناء الأصوات محفوظة في `build/voice-manifests/` — المرجع الوحيد لتقسيم المتكلمين. ممنوع تعديلها أو حذفها.**
  / **Voice build manifests live in `build/voice-manifests/` — the single source of truth for speaker split. Never edited or deleted.**
## ٢. المشغّل — The player
- شريط التقدّم مداه = **طول الملف الصوتي الحقيقي دايمًا**، مهما كان ترتيب تحميل السينك.
  / **The progress bar max always equals the real audio duration**, whatever the load order of the sync file.
- التظليل **مستمر بين المقاطع**، مايقفش عند فاصل بين مقطعين.
  / **Word highlighting is continuous across segments; it never stops at a gap.**

## ٣. النشر — Publishing
- **ممنوع نشر عدد من غير صوت وسينك.** أي عدد من غير `<audio>` أو من غير `issues/issue-NN-sync.json` يترفض.
  / **An issue is never published without audio and sync.**
- بوابة الفحص: `./check-issue.sh` قبل أي نشر، ولازم تعدّي.
  / **Gate: run `./check-issue.sh` before publishing; it must pass.**
- أي نص لاهوتي مايتنشرش قبل مراجعة عقائدية سطر بسطر وموافقة مينا.
  / **No theological text is published before line-by-line doctrinal review and Mina's approval.**

## ٤. الشكل — Design
- القالب والتصميم زي ما هما. **ممنوع أي تغيير في التصميم من غير كلام صريح من مينا.**
  / **The template and design are frozen; no design change without Mina's explicit instruction.**
