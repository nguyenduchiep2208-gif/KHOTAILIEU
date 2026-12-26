#!/usr/bin/env python3
"""Cac tuy chon trinh bay bo sung cua ban in, bat theo tung bo tai lieu.

Khai bao trong khoa "in" cua scripts/bo_tai_lieu.py:
    khung_chu_thich   chu thich (blockquote) thanh khung nen nhat, vien trai, mau theo nhan
    cot_theo_noi_dung do rong cot bang chia theo luong chu, hang tieu de co nen
    gach_dau_dong     danh sach dung dau "-" va "+" theo Nghi dinh 30/2020/ND-CP
    hinh              can giua hinh ve va chu thich "Hinh N."
    bia               noi dung trang bia: {"tren": str, "phan": [str, ...], "duoi": str}
"""
import re
from functools import lru_cache

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import ImageFont

# mau: (vien trai, nen); nen rat nhat de in den trang van doc ro
MAU = {
    "CẢNH BÁO": ("B7791F", "FDF6E7"),
    "BẮT BUỘC": ("A32A2A", "FBEEEE"),
    "CẦN ĐỐI CHIẾU": ("2C6FA8", "EDF4FA"),
    "MỚI 2025": ("2F7D4F", "EEF7F1"),
    "MỚI 2026": ("2F7D4F", "EEF7F1"),
    "TP.HCM": ("6A3FB0", "F3EFFA"),
    "KINH NGHIỆM": ("1F7A7A", "EAF5F5"),
    "GỢI Ý": ("5B6B1F", "F4F6E8"),
    "VÍ DỤ": ("3B5B92", "EEF2F9"),
    "VỤ ÁN": ("5A5F6B", "F1F2F4"),
}
MAC_DINH = ("7A1B1B", "F7F4F0")
RONG = 9071                      # be rong vung chu 16 cm, don vi twip


def _con(cha, the, **thuoc):
    e = OxmlElement(the)
    for k, v in thuoc.items():
        e.set(qn("w:" + k), str(v))
    cha.append(e)
    return e


def _kieu(p):
    ppr = p.find(qn("w:pPr"))
    st = ppr.find(qn("w:pStyle")) if ppr is not None else None
    return st.get(qn("w:val")) if st is not None else ""


def _chu(p):
    return "".join(t.text or "" for t in p.iter(qn("w:t")))


# ---------------------------------------------------------------- khung chu thich
THU_TU_PPR = ["pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr", "widowControl",
              "numPr", "suppressLineNumbers", "pBdr", "shd", "tabs", "suppressAutoHyphens",
              "kinsoku", "wordWrap", "overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN",
              "bidi", "adjustRightInd", "snapToGrid", "spacing", "ind", "contextualSpacing",
              "mirrorIndents", "suppressOverlap", "jc", "textDirection", "textAlignment",
              "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr", "pPrChange"]


def _xep_ppr(ppr):
    """Sap lai phan tu con cua w:pPr dung thu tu luoc do OOXML."""
    vt = {qn("w:" + t): i for i, t in enumerate(THU_TU_PPR)}
    con = sorted(list(ppr), key=lambda e: vt.get(e.tag, 99))
    for e in list(ppr):
        ppr.remove(e)
    for e in con:
        ppr.append(e)


def _thay(ppr, the, **thuoc):
    cu = ppr.find(qn(the))
    if cu is not None:
        ppr.remove(cu)
    return _con(ppr, the, **thuoc)


def khung_chu_thich(doc):
    body = doc.element.body
    nhom, tat_ca = [], []
    for el in list(body):
        if el.tag == qn("w:p") and _kieu(el) == "BlockText":
            nhom.append(el)
            continue
        if nhom:
            tat_ca.append(nhom)
            nhom = []
    if nhom:
        tat_ca.append(nhom)
    for nhom in tat_ca:
        m = re.match(r"\s*\[([^\]]+)\]", _chu(nhom[0]))
        vien, nen = MAU.get(m.group(1), MAC_DINH) if m else MAC_DINH
        for i, p in enumerate(nhom):
            ppr = p.find(qn("w:pPr"))
            bd = _thay(ppr, "w:pBdr")
            for canh in ("top", "left", "bottom", "right"):
                if canh == "left":
                    _con(bd, "w:left", val="single", sz="36", space="8", color=vien)
                else:
                    _con(bd, "w:" + canh, val="single", sz="4", space="4", color=nen)
            _thay(ppr, "w:shd", val="clear", color="auto", fill=nen)
            la_ds = ppr.find(qn("w:numPr")) is not None
            if not la_ds:
                _thay(ppr, "w:ind", left="284", right="142", firstLine="0")
            _thay(ppr, "w:spacing", before="140" if i == 0 else "0",
                  after="160" if i == len(nhom) - 1 else "60", line="269", lineRule="auto")
            _xep_ppr(ppr)
    return len(tat_ca)


# ---------------------------------------------------------------- do rong cot bang
def _phong(dam):
    ten = "LiberationSerif-Bold.ttf" if dam else "LiberationSerif-Regular.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/liberation/{ten}", 110)


PHONG = {}


@lru_cache(maxsize=200000)
def _do(chu, dam):
    """Be rong chuoi chu, co 11 pt, don vi twip."""
    if dam not in PHONG:
        PHONG[dam] = _phong(dam)
    return PHONG[dam].getlength(chu) / 10 * 20


def chia_cot(o_bang, tong=RONG, le=230, buoc=60):
    """o_bang: danh sach hang, moi hang la danh sach chuoi. Tra ve do rong tung cot.

    Cap phat dan be rong cho cot dang quyet dinh chieu cao cua nhieu hang nhat,
    de tong chieu cao bang thap nhat ma tu dai nhat van khong bi cat.
    """
    n = max(len(h) for h in o_bang)
    dai = [[0.0] * n for _ in o_bang]
    toi_thieu = [560.0] * n
    for i, h in enumerate(o_bang):
        for j, chu in enumerate(h):
            dam = i == 0
            dai[i][j] = max((_do(d, dam) for d in chu.split("\n")), default=0) if chu else 0
            so_dong = chu.count("\n") + 1
            dai[i][j] = max(dai[i][j], _do(chu.replace("\n", " "), dam) if so_dong == 1 else dai[i][j])
            for tu in re.split(r"[\s/]+", chu):
                toi_thieu[j] = max(toi_thieu[j], _do(tu, dam) + le)
    s = sum(toi_thieu)
    if s >= tong:
        return [int(w * tong / s) for w in toi_thieu]
    w = toi_thieu[:]

    def cao(w):
        t = 0.0
        for i in range(len(o_bang)):
            ds = [max(1.0, dai[i][j] / (w[j] - le + 1)) if dai[i][j] else 0 for j in range(n)]
            t += max(ds) + 0.02 * sum(ds)
        return t

    con_lai = tong - s
    hien = cao(w)
    while con_lai >= buoc:
        tot, chon = 0.0, None
        for j in range(n):
            thu = w[:]
            thu[j] += buoc
            loi = hien - cao(thu)
            if loi > tot + 1e-9:
                tot, chon = loi, j
        if chon is None:
            break
        w[chon] += buoc
        hien -= tot
        con_lai -= buoc
    if con_lai > 0:              # phan du chia deu cho cac cot khong phai cot so thu tu
        dau = [c.strip().upper() for c in o_bang[0]] + [""] * n
        cot = [j for j in range(n) if dau[j] not in ("STT", "TT", "SỐ", "KÝ HIỆU")] or list(range(n))
        for j in cot:
            w[j] += con_lai / len(cot)
    return [int(x) for x in w]


def cot_theo_noi_dung(doc):
    for tb in doc.tables:
        o = [[c.text for c in r.cells] for r in tb.rows]
        w = chia_cot(o)
        t = tb._tbl
        pr = t.tblPr
        for the in ("w:tblLayout", "w:tblW"):
            e = pr.find(qn(the))
            if e is not None:
                pr.remove(e)
        _con(pr, "w:tblW", w=sum(w), type="dxa")
        _con(pr, "w:tblLayout", type="fixed")
        grid = t.find(qn("w:tblGrid"))
        for e in list(grid):
            grid.remove(e)
        for x in w:
            _con(grid, "w:gridCol", w=x)
        for ri, r in enumerate(tb.rows):
            for j, c in enumerate(r.cells):
                tcpr = c._tc.get_or_add_tcPr()
                cu = tcpr.find(qn("w:tcW"))
                if cu is not None:
                    tcpr.remove(cu)
                e = OxmlElement("w:tcW")
                e.set(qn("w:w"), str(w[j]))
                e.set(qn("w:type"), "dxa")
                tcpr.insert(0, e)
                if ri == 0:
                    _con(tcpr, "w:shd", val="clear", color="auto", fill="E9ECF1")


# ---------------------------------------------------------------- danh sach dau "-" va "+"
def gach_dau_dong(doc):
    num = doc.part.numbering_part.element
    for an in num.findall(qn("w:abstractNum")):
        cap = an.findall(qn("w:lvl"))
        if not cap or cap[0].find(qn("w:numFmt")).get(qn("w:val")) != "bullet":
            continue
        for lv in cap:
            i = int(lv.get(qn("w:ilvl")))
            lv.find(qn("w:lvlText")).set(qn("w:val"), "-" if i % 2 == 0 else "+")
            rpr = lv.find(qn("w:rPr"))
            if rpr is not None:
                lv.remove(rpr)
            rpr = _con(lv, "w:rPr")
            rf = _con(rpr, "w:rFonts")
            for a in ("ascii", "hAnsi", "cs"):
                rf.set(qn("w:" + a), "Times New Roman")
            ppr = lv.find(qn("w:pPr"))
            if ppr is not None:
                _thay(ppr, "w:ind", left=567 + 397 * i, hanging=283)


# ---------------------------------------------------------------- hinh ve
def hinh(doc):
    ds = [el for el in doc.element.body if el.tag == qn("w:p")]
    for i, p in enumerate(ds):
        co_hinh = next(p.iter(qn("w:drawing")), None) is not None
        chu = _chu(p).strip()
        if co_hinh and not chu:
            ppr = p.get_or_add_pPr()
            _thay(ppr, "w:keepNext")
            _thay(ppr, "w:spacing", before="160", after="60", line="240", lineRule="auto")
            _thay(ppr, "w:ind", left="0", firstLine="0")
            _thay(ppr, "w:jc", val="center")
            _xep_ppr(ppr)
        elif i and re.match(r"Hình \d+\.", chu) and next(ds[i - 1].iter(qn("w:drawing")), None) is not None:
            ppr = p.get_or_add_pPr()
            _thay(ppr, "w:spacing", before="0", after="200", line="252", lineRule="auto")
            _thay(ppr, "w:ind", left="284", right="284", firstLine="0")
            _thay(ppr, "w:jc", val="center")
            _xep_ppr(ppr)
            for r in p.iter(qn("w:r")):
                rpr = r.find(qn("w:rPr"))
                if rpr is None:
                    rpr = OxmlElement("w:rPr")
                    r.insert(0, rpr)
                for the in ("w:sz", "w:szCs"):
                    _thay(rpr, the, val="24")


# ---------------------------------------------------------------- trang bia
def bia(doc, nd):
    ten = {s.style_id: s for s in doc.styles}
    ps = doc.paragraphs
    dau = {ma: next((p for p in ps[:8] if p.style.style_id == ma), None)
           for ma in ("Title", "Subtitle", "Date")}
    tieu, phu, ngay = dau["Title"], dau["Subtitle"], dau["Date"]
    do = RGBColor(0x7A, 0x1B, 0x1B)

    def dong(truoc, chu, co, dam=False, nghieng=False, tren=0, duoi=0, mau=None, canh="giua"):
        p = truoc.insert_paragraph_before()
        p.style = ten["Normal"]
        pf = p.paragraph_format
        pf.first_line_indent, pf.space_before, pf.space_after = Cm(0), Pt(tren), Pt(duoi)
        pf.line_spacing = 1.15
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if canh == "giua" else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(chu)
        r.font.size, r.font.bold, r.font.italic = Pt(co), dam, nghieng
        r.font.name = "Times New Roman"
        if mau is not None:
            r.font.color.rgb = mau
        return p

    dong(tieu, nd["tren"], 13, tren=54, duoi=40)
    for p, co, tren, duoi in ((tieu, 28, 18, 18), (phu, 15, 16, 34)):
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(tren), Pt(duoi)
        p.paragraph_format.line_spacing = 1.2
        for r in p.runs:
            r.font.size = Pt(co)
            if p is tieu:
                r.font.color.rgb = do
    ppr = tieu._p.get_or_add_pPr()
    bd = _thay(ppr, "w:pBdr")
    for canh in ("top", "bottom"):
        _con(bd, "w:" + canh, val="single", sz="12", space="14", color="7A1B1B")
    _xep_ppr(ppr)
    for i, chu in enumerate(nd["phan"]):
        p = dong(ngay, chu, 13, tren=0, duoi=7, canh="trai")
        p.paragraph_format.left_indent = Cm(1.6)
        p.paragraph_format.right_indent = Cm(1.0)
    ngay.paragraph_format.space_before = Pt(60)
    ngay.paragraph_format.first_line_indent = Cm(0)
    ngay.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in ngay.runs:
        r.font.size, r.font.italic, r.font.name = Pt(13), True, "Times New Roman"


def ap_dung(doc, tuy):
    if tuy.get("khung_chu_thich"):
        print(f"  khung chu thich: {khung_chu_thich(doc)}")
    if tuy.get("cot_theo_noi_dung"):
        cot_theo_noi_dung(doc)
        print(f"  bang chia cot theo noi dung: {len(doc.tables)}")
    if tuy.get("gach_dau_dong"):
        gach_dau_dong(doc)
    if tuy.get("hinh"):
        hinh(doc)
    if tuy.get("bia"):
        bia(doc, tuy["bia"])
