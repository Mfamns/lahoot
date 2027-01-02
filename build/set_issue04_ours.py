# -*- coding: utf-8 -*-
"""يستبدل قسم «٢. رأي الكنيسة القبطية الأرثوذكسية» في ملحق ٠٤ بالنص المعتمد حرفيًا،
ويضيف مراجعه الستة في آخر الملحق. ما بيلمسش أي سطر تاني."""
import io, re

READ = '/tmp/lahoot/read-04.html'
SLIDES = '/tmp/lahoot/slides-04.html'

PARAS = [
 "نَقُولُ فِي قَانُونِ إِيمَانِنَا: «وَبِالكَنِيسَةِ الوَاحِدَةِ الجَامِعَةِ الرَّسُولِيَّةِ. نَعْتَرِفُ بِمَعْمُودِيَّةٍ وَاحِدَةٍ لِمَغْفِرَةِ الخَطَايَا». [١]",
 "وَكَلِمَةُ «كَنِيسَة» تَدُلُّ عِنْدَنَا عَلَى ثَلَاثَةِ أُمُورٍ: مَبْنَى الكَنِيسَةِ، وَجَمَاعَةِ المُؤْمِنِينَ، وَالرِّئَاسَةِ الكَنَسِيَّةِ أَوْ رِجَالِ الكَهَنُوتِ. [٢]",
 "وَهِيَ وَاحِدَةٌ فِي الإِيمَانِ وَالعَقِيدَةِ: «جَسَدٌ وَاحِدٌ وَرُوحٌ وَاحِدٌ… رَبٌّ وَاحِدٌ، إِيمَانٌ وَاحِدٌ، مَعْمُودِيَّةٌ وَاحِدَةٌ» (أَفَسُس ٤: ٤-٥)؛ «وَكُلُّ مَنْ كَانَ يَخْرُجُ عَنْ هَذَا الإِيمَانِ الوَاحِدِ، كَانَتِ الكَنِيسَةُ تَفْصِلُهُ عَنْ عُضْوِيَّتِهَا وَتُبْقِي هِيَ وَاحِدَةً فِي إِيمَانِهَا، وَهَكَذَا فَعَلَتْ مَعَ كُلِّ المُبْتَدِعِينَ وَالهَرَاطِقَةِ فِي زَمَنِ المَجَامِعِ المُقَدَّسَةِ». [٣]",
 "وَوَحْدَتُهَا ظَاهِرَةٌ حَوْلَ الأُسْقُفِ: «حَيْثُمَا يَكُونُ الأُسْقُفُ هُنَاكَ الجَمْعُ؛ كَمَا أَنَّهُ حَيْثُمَا يَكُونُ يَسُوعُ المَسِيحُ هُنَاكَ الكَنِيسَةُ الجَامِعَةُ». [٤]",
 "وَرَأْسُهَا وَاحِدٌ: «هُوَ رَأْسُ الجَسَدِ، الكَنِيسَةِ» (كُولُوسِّي ١: ١٨). [٥]",
 "وَكَنِيسَتُنَا فِي مِصْرَ هِيَ كَرْسِيُّ الإِسْكَنْدَرِيَّةِ: «اسْتُشْهِدَ الرَّسُولُ العَظِيمُ القِدِّيسُ مَرْقُسُ كَارُوزُ الدِّيَارِ المِصْرِيَّةِ وَأَوَّلُ بَابَاوَاتِ الإِسْكَنْدَرِيَّةِ»، وَبَيْتُهُ كَانَ أَوَّلَ كَنِيسَةٍ مَسِيحِيَّةٍ. [٦]",
]

REFS = [
 ("١", "قانون الإيمان القبطي", "https://st-takla.org/Prayers-Slawat/Pray-Archive-11-20/Coptic-Prayer-14-Coptic-Faith-Canon_.html"),
 ("٢", "شنودة، «قانون الإيمان»، ف٣٧ «الكنيسة»", "https://st-takla.org/Full-Free-Coptic-Books/His-Holiness-Pope-Shenouda-III-Books-Online/35-Kanoun-El-Iman/Christian-Faith__37-Church-intro.html"),
 ("٣", "شنودة، «قانون الإيمان»، ف٤١ «كنيسة واحدة»", "https://st-takla.org/Full-Free-Coptic-Books/His-Holiness-Pope-Shenouda-III-Books-Online/35-Kanoun-El-Iman/Christian-Faith__41-Church-One.html"),
 ("٤", "إغناطيوس الأنطاكي، إلى أهل سميرنا، ف٨", "https://www.newadvent.org/fathers/0109.htm"),
 ("٥", "كولوسي ١: ١٨", ""),
 ("٦", "السنكسار القبطي، ٣٠ برمودة", "https://st-takla.org/Full-Free-Coptic-Books/Synaxarium-or-Synaxarion/Saints-Feasts/08-Bermodah/30-Bermodah-1-Mark.html"),
]

def spans(text, start=0):
    toks = text.split()
    return ' '.join('<span class="w" data-w="%d">%s</span>' % (start + i, t) for i, t in enumerate(toks))

def body_read():
    out = []
    for p in PARAS:
        out.append('<p>%s</p>' % spans(p))
    return ''.join(out)

def body_plain():
    return ''.join('<p>%s</p>' % p for p in PARAS)

def refs_html():
    rows = []
    for num, title, url in REFS:
        if url:
            rows.append('<li>[%s] %s: <a href="%s" target="_blank" rel="noopener">%s</a></li>' % (num, title, url, url))
        else:
            rows.append('<li>[%s] %s</li>' % (num, title))
    return '<div class="appxsrc"><b>مَرَاجِعُ هَذَا القِسْم:</b><ul>' + ''.join(rows) + '</ul></div>'

def replace_section(path, sid, builder):
    s = io.open(path, encoding='utf-8').read()
    m = re.search(r'(<section class="seg[^"]*" id="%s"[^>]*>)(.*?)(</section>)' % sid, s, re.S)
    assert m, (path, sid)
    inner = m.group(2)
    h = re.search(r'<h2>.*?</h2>', inner, re.S).group(0)
    chip = re.search(r'<div class="thchip">.*?</div>', inner, re.S)
    chip = chip.group(0) if chip else ''
    new = h + chip + builder()
    s = s[:m.start(2)] + new + s[m.end(2):]
    io.open(path, 'w', encoding='utf-8').write(s)
    return len(new)

print('read-04 s23:', replace_section(READ, 's23', body_read))

# المراجع في آخر الملحق (قسم مصادر الملحق في read-04)
s = io.open(READ, encoding='utf-8').read()
m = re.search(r'<section class="seg[^"]*" id="s31"[^>]*>.*?</section>', s, re.S)
if m and 'مَرَاجِعُ هَذَا القِسْم' not in m.group(0):
    sec = m.group(0)
    new = sec.replace('</section>', refs_html() + '</section>')
    s = s[:m.start()] + new + s[m.end():]
    io.open(READ, 'w', encoding='utf-8').write(s)
    print('مراجع اتضافت في s31')
