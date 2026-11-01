#!/usr/bin/env python3
"""Do cac dau hieu van phong may viet trong ban thao So tay Dieu tra vien.

Doi chieu theo quy tac tai skill vanphong-luanan: tu cuong dieu, cum sao do may
viet, an du, cau tuong phan phu dinh, nhan xung ngoi thu nhat va thu hai, cau
hoi tu tu, cau ngan kieu cach ngon.
"""
import re
import sys
from pathlib import Path

NHOM = {
    "cường điệu": [r"\brất\b", r"hết sức", r"vô cùng", r"cực kỳ", r"\btuyệt đối\b",
                   r"\bhoàn toàn\b", r"\bduy nhất\b", r"chưa từng", r"đáng báo động",
                   r"nhức nhối", r"chấn động", r"\bkhổng lồ\b", r"\bto lớn\b",
                   r"\bvô số\b", r"\bbùng nổ\b", r"\btràn lan\b", r"\bmạnh mẽ\b"],
    "cụm máy viết": [r"không thể phủ nhận", r"có thể nói", r"rõ ràng là", r"nói cách khác",
                     r"điều quan trọng", r"cần nhấn mạnh", r"đáng chú ý", r"chính vì vậy",
                     r"nhìn chung", r"trong bối cảnh", r"góp phần quan trọng",
                     r"đóng vai trò then chốt", r"mở ra hướng", r"tạo tiền đề vững chắc",
                     r"đáp ứng yêu cầu ngày càng cao", r"tóm lại", r"hy vọng",
                     r"cần lưu ý rằng", r"điều này có nghĩa"],
    "ẩn dụ": [r"xương sống", r"chìa khóa", r"nút thắt", r"điểm nghẽn", r"bức tranh",
              r"mảnh ghép", r"con dao hai lưỡi", r"tảng băng", r"huyết mạch",
              r"cánh tay nối dài", r"bước ngoặt", r"kỷ nguyên", r"nguyên tắc vàng",
              r"quy tắc vàng", r"kim chỉ nam", r"đòn bẩy", r"bệ phóng", r"điểm sáng",
              r"làn sóng", r"vũ khí", r"lá chắn", r"sợi chỉ đỏ"],
    "tương phản phủ định": [r"không phải là .{0,40} mà", r"không chỉ .{0,40} mà còn",
                            r"chứ không phải", r"không nằm ở", r"không đơn thuần"],
    "khẳng định mức độ": [r"ý nghĩa quyết định", r"quyết định giá trị", r"thực sự là",
                          r"quan trọng nhất", r"yếu tố then chốt", r"vai trò quyết định",
                          r"có ý nghĩa sống còn", r"mang tính quyết định"],
    "nhân xưng": [r"\bbạn\b", r"chúng ta", r"chúng tôi", r"\btôi\b", r"\bta thấy\b"],
    "khẩu ngữ": [r"hay nhầm", r"thì hỏng", r"thuộc lòng", r"\bcái mà\b", r"\bthứ\b(?= không)",
                 r"dồn dập", r"\bhỏng\b", r"\bmất trắng\b", r"\btay không\b"],
    "gạch ngang dài": [r"—", r"–"],
}
CAU_HOI = re.compile(r"\?")
# Cau ngan kieu cach ngon: hai cau lien tiep, cau dau duoi 9 tu, trong dong liet ke
CACH_NGON = re.compile(r"^\s*(?:[-+*]|\d+\.)\s+([^.|]{5,60})\.\s+[A-ZĐÂĂÊÔƠƯÁÀẢÃẠ]")


def quet(duong_dan):
    ket_qua = []
    for f in duong_dan:
        inblk = False
        for i, ln in enumerate(f.read_text(encoding="utf-8").split("\n"), 1):
            if ln.startswith("```"):
                inblk = not inblk
                continue
            if inblk or not ln.strip():
                continue
            loi = []
            for ten, mau in NHOM.items():
                for m in mau:
                    if re.search(m, ln, re.IGNORECASE):
                        loi.append(f"{ten}:{m}")
            if CAU_HOI.search(ln):
                loi.append("câu hỏi")
            if CACH_NGON.match(ln):
                loi.append("câu cách ngôn")
            if loi:
                ket_qua.append((f.as_posix(), i, ", ".join(loi), ln.strip()))
    return ket_qua


if __name__ == "__main__":
    goc = Path(__file__).resolve().parent.parent / "SO-TAY-DIEU-TRA-VIEN"
    muc = sys.argv[1:] or ["*"]
    tep = []
    for m in muc:
        tep += sorted(goc.glob(f"{m}.md")) + sorted((goc / "phu-luc").glob(f"{m}.md"))
    tep = sorted(set(tep))
    kq = quet(tep)
    hien = Path("")
    for f, i, loi, ln in kq:
        if f != hien.as_posix():
            print(f"\n===== {f} =====")
            hien = Path(f)
        print(f"{i:5d} [{loi}]")
        print(f"      {ln[:300]}")
    print(f"\nTổng: {len(kq)} dòng cần xem lại trong {len(tep)} tệp")
