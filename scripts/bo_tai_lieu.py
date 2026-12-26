#!/usr/bin/env python3
"""Cau hinh cac bo tai lieu trong kho, dung chung cho ban HTML va ban in.

Chon bo tai lieu bang bien moi truong BO (mac dinh: SO-TAY-DIEU-TRA-VIEN).
Script bash doc mot gia tri cau hinh bang lenh:
    python3 -I scripts/bo_tai_lieu.py <BO> <khoa>
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAC_DINH = "SO-TAY-DIEU-TRA-VIEN"

CAU_HINH = {
    # ------------------------------------------------------------------
    "SO-TAY-DIEU-TRA-VIEN": {
        "ten_tep": "SO TAY DIEU TRA VIEN",
        "meta": "meta.yaml",
        # Trang ngan cach chen truoc tep co tien to tuong ung trong ban in
        "ngan_cach": [],
        "html": {
            "title": "Sổ tay Điều tra viên",
            "description": "Sổ tay Điều tra viên: {n_pages} phần và phụ lục, {n_sec} mục tra cứu, "
                           "cập nhật pháp luật tố tụng hình sự đến ngày 28/10/2026.",
            "h1": "Sổ tay Điều tra viên",
            "sub": "Tài liệu nghiệp vụ tra cứu, áp dụng pháp luật tố tụng hình sự",
            "badges": ["Phiên bản 1.0", "Biên soạn 28/10/2026", "Cập nhật pháp luật đến 28/10/2026",
                       "23 phần và 6 phụ lục", "{n_sec} mục tra cứu"],
            "warn": (
                "    <b>Cảnh báo sử dụng.</b> Đây là tài liệu tham khảo nghiệp vụ, không phải văn bản\n"
                "    quy phạm pháp luật và không thay thế văn bản quy phạm pháp luật. Trước khi ban hành\n"
                "    bất kỳ quyết định tố tụng nào, phải đối chiếu văn bản gốc trên Công báo hoặc Cơ sở\n"
                "    dữ liệu quốc gia về pháp luật và kiểm tra tình trạng hiệu lực. Các nội dung đánh dấu\n"
                "    <span class=\"tag tag-check\">CẦN ĐỐI CHIẾU</span> là nội dung bắt buộc phải kiểm tra lại\n"
                "    văn bản gốc trước khi áp dụng."
            ),
            "placeholder": "Tra cứu theo mục, ví dụ: thời hạn tạm giam, khám xét, kê biên, "
                           "tài sản mã hóa, xử lý chuyển hướng",
            "footer": (
                "    Tài liệu được biên soạn và lưu trữ phục vụ công tác nghiên cứu, tra cứu nghiệp vụ cá nhân.\n"
                "    Bản Markdown gốc nằm cùng thư mục để đọc trực tiếp trên GitHub."
            ),
            "groups": [
                ("Phần mở đầu", ["00"]),
                ("Khối A. Nền tảng pháp lý và tổ chức", ["01", "02", "03", "04"]),
                ("Khối B. Quy trình tố tụng", ["05", "06", "07", "08", "09", "10", "11", "12", "13"]),
                ("Khối C. Chuyên đề điều tra", ["14", "15", "16", "17", "18"]),
                ("Khối D. Kỹ năng và kỷ luật nghiệp vụ", ["19", "20", "21", "22"]),
                ("Phụ lục tra cứu", ["PL"]),
            ],
            "quick": [
                ("Vừa tiếp nhận tin báo, chưa rõ thẩm quyền", "05-tiep-nhan-giai-quyet-nguon-tin.html"),
                ("Sắp hết thời hạn, cần tra mốc gia hạn", "phu-luc/PL-A-bang-tra-cuu-thoi-han.html"),
                ("Việc phải làm trong 24 giờ đầu", "phu-luc/PL-C-checklist-tac-nghiep.html"),
                ("Cần giữ người trong trường hợp khẩn cấp", "07-bien-phap-ngan-chan.html"),
                ("Chuẩn bị khởi tố bị can", "06-khoi-to-vu-an-khoi-to-bi-can.html"),
                ("Cần tạm giam, tra căn cứ Điều 119", "07-bien-phap-ngan-chan.html"),
                ("Cần khám xét, tra thành phần bắt buộc", "09-cac-hoat-dong-dieu-tra.html"),
                ("Cần phong tỏa tài khoản, kê biên tài sản", "08-bien-phap-cuong-che-ke-bien-phong-toa.html"),
                ("Thu giữ điện thoại, máy tính, dữ liệu", "15-chuyen-de-chung-cu-dien-tu-tai-san-so.html"),
                ("Phát hiện ví tài sản mã hóa", "15-chuyen-de-chung-cu-dien-tu-tai-san-so.html"),
                ("Cần trưng cầu giám định, yêu cầu định giá", "11-giam-dinh-dinh-gia.html"),
                ("Bị can là người dưới 18 tuổi", "17-chuyen-de-nguoi-chua-thanh-nien.html"),
                ("Doanh nghiệp có dấu hiệu phạm tội", "16-chuyen-de-phap-nhan-thuong-mai.html"),
                ("Tài sản, đối tượng ở nước ngoài", "18-thu-hoi-tai-san-hop-tac-quoc-te.html"),
                ("Chuẩn bị kết thúc điều tra", "12-ket-thuc-dieu-tra.html"),
                ("Viện kiểm sát trả hồ sơ điều tra bổ sung", "21-sai-sot-thuong-gap-phong-ngua.html"),
                ("Bị can kêu oan, tố cáo bức cung", "22-dao-duc-nghe-nghiep-trach-nhiem-phap-ly.html"),
                ("Tra văn bản đã bị thay thế", "phu-luc/PL-D-danh-muc-van-ban-phap-luat.html"),
                ("Tra biểu mẫu theo giai đoạn", "phu-luc/PL-B-danh-muc-bieu-mau.html"),
                ("Xem sơ đồ quy trình tố tụng", "phu-luc/PL-F-so-do-quy-trinh.html"),
            ],
        },
    },
    # ------------------------------------------------------------------
    "TOI-PHAM-DAU-THAU": {
        "ten_tep": "TOI PHAM DAU THAU",
        "meta": "meta-toi-pham-dau-thau.yaml",
        # Tuy chon trinh bay rieng cua ban in, xem scripts/word/trinh_bay_rieng.py
        "in": {
            "khung_chu_thich": True,
            "cot_theo_noi_dung": True,
            "gach_dau_dong": True,
            "bo_duong_ke": True,
            "tieu_de_phan_cap": True,
            "hinh": True,
            "bia": {
                "tren": "TÀI LIỆU CHUYÊN SÂU PHỤC VỤ CÔNG TÁC TRINH SÁT, ĐIỀU TRA",
                "phan": [
                    "Phần thứ nhất. Hiểu đấu thầu để nhìn ra tội phạm",
                    "Phần thứ hai. Từ dấu hiệu đến chứng cứ: trinh sát và điều tra",
                    "Phần thứ ba. Lĩnh vực trọng tâm: y tế, giáo dục, văn hóa, thể thao, du lịch",
                    "Phần thứ tư. Các lĩnh vực khác: bảo hiểm, xây dựng, công nghệ thông tin, "
                    "công ích, lựa chọn nhà đầu tư",
                    "Phần thứ năm. Phòng ngừa và kiến nghị",
                    "Phụ lục A đến H. Công cụ tra cứu và tác nghiệp",
                ],
            },
        },
        "ngan_cach": [
            ("01", "PHẦN THỨ NHẤT. HIỂU ĐẤU THẦU ĐỂ NHÌN RA TỘI PHẠM",
             "Gồm Chương 1 đến Chương 6. Đọc xong phần này, bạn hiểu một gói thầu vận hành ra sao, "
             "tiền rời khỏi ngân sách ở khâu nào, luật nào áp dụng cho thời điểm nào, hành vi nào là "
             "tội phạm và người phạm tội thường làm cách gì."),
            ("07", "PHẦN THỨ HAI. TỪ DẤU HIỆU ĐẾN CHỨNG CỨ",
             "Gồm Chương 7 và Chương 8. Phần này đi theo trình tự công việc: nắm tình hình, sàng lọc, "
             "xác minh, củng cố thành chứng cứ, xác định thiệt hại, chứng minh vai trò từng người và "
             "thu hồi tài sản."),
            ("09", "PHẦN THỨ BA. LĨNH VỰC TRỌNG TÂM",
             "Gồm Chương 9 đến Chương 13: y tế, giáo dục, văn hóa, thể thao, du lịch. Mỗi chương có "
             "cùng một bố cục: ngành đó mua sắm thế nào, kịch bản phạm tội, dữ liệu chìa khóa, cách "
             "tính thiệt hại, lập luận bào chữa thường gặp và một tình huống giải trọn vẹn."),
            ("14", "PHẦN THỨ TƯ. CÁC LĨNH VỰC KHÁC",
             "Gồm Chương 14 đến Chương 18: bảo hiểm; xây dựng, giao thông; công nghệ thông tin; dịch vụ "
             "công ích, môi trường; lựa chọn nhà đầu tư, dự án PPP, đất đai."),
            ("19", "PHẦN THỨ NĂM. PHÒNG NGỪA VÀ KIẾN NGHỊ",
             "Gồm Chương 19: biến kết quả điều tra thành kiến nghị khắc phục sơ hở, thiếu sót."),
        ],
        "html": {
            "title": "Tội phạm trong lĩnh vực đấu thầu",
            "description": "Tài liệu chuyên sâu về tội phạm trong lĩnh vực đấu thầu: {n_pages} chương và "
                           "phụ lục, {n_sec} mục tra cứu, cập nhật pháp luật đến ngày 26/12/2026.",
            "h1": "Tội phạm trong lĩnh vực đấu thầu",
            "sub": "Đọc để hiểu cách một gói thầu bị thao túng, và để làm được: trinh sát, xác minh, "
                   "điều tra, chứng minh. Trọng tâm: y tế, giáo dục, văn hóa, thể thao, du lịch",
            "badges": ["Phiên bản 2.0", "Biên soạn 26/12/2026", "Cập nhật pháp luật đến 26/12/2026",
                       "20 chương và 8 phụ lục", "{n_sec} mục tra cứu"],
            "warn": (
                "    <b>Cảnh báo sử dụng.</b> Đây là tài liệu tham khảo nghiệp vụ, không phải văn bản\n"
                "    quy phạm pháp luật. Pháp luật đang chuyển giao: Luật Đấu thầu, Bộ luật Hình sự và\n"
                "    Bộ luật Tố tụng hình sự năm 2026 cùng có hiệu lực từ ngày 01/3/2027. Trước khi ban\n"
                "    hành quyết định tố tụng phải đối chiếu văn bản gốc và xác định đúng văn bản áp dụng\n"
                "    tại thời điểm xảy ra hành vi. Nội dung đánh dấu <span class=\"tag tag-check\">CẦN ĐỐI CHIẾU</span>\n"
                "    bắt buộc phải kiểm tra lại văn bản gốc trước khi áp dụng."
            ),
            "placeholder": "Tra cứu theo mục, ví dụ: thông thầu, máy đặt, suất ăn bán trú, sự kiện, "
                           "tu bổ di tích, thiệt hại, Điều 222, Điều 207",
            "footer": (
                "    Tài liệu được biên soạn và lưu trữ phục vụ công tác nghiên cứu, tra cứu nghiệp vụ cá nhân.\n"
                "    Bản Markdown gốc nằm cùng thư mục để đọc trực tiếp trên GitHub."
            ),
            "groups": [
                ("Bắt đầu từ đây", ["00"]),
                ("Phần thứ nhất. Hiểu đấu thầu để nhìn ra tội phạm", ["01", "02", "03", "04", "05", "06"]),
                ("Phần thứ hai. Từ dấu hiệu đến chứng cứ", ["07", "08"]),
                ("Phần thứ ba. Lĩnh vực trọng tâm", ["09", "10", "11", "12", "13"]),
                ("Phần thứ tư. Các lĩnh vực khác", ["14", "15", "16", "17", "18"]),
                ("Phần thứ năm. Phòng ngừa và kiến nghị", ["19"]),
                ("Phụ lục: công cụ tra cứu và tác nghiệp", ["PL"]),
            ],
            "quick": [
                ("Chỉ có 15 phút, cần nắm điều cốt lõi", "00-cach-doc-va-dieu-cot-loi.html"),
                ("Chưa từng làm về đấu thầu, cần hiểu từ gốc", "01-dau-thau-van-hanh-the-nao.html"),
                ("Muốn thấy một gói thầu bị thao túng ra sao, từng bước", "02-di-theo-mot-goi-thau.html"),
                ("Không rõ luật cũ hay luật mới áp dụng cho hành vi", "03-phap-luat-dau-thau-dung-thoi-diem.html"),
                ("Định tội danh: Điều 222 hay tham ô, nhận hối lộ", "04-dinh-toi-trong-dau-thau.html"),
                ("Nhận diện quân xanh, quân đỏ, nhóm thông thầu", "05-phuong-thuc-thu-doan-va-lo-hong.html"),
                ("Có đơn tố giác, cần kế hoạch xác minh", "07-trinh-sat-phat-hien.html"),
                ("Tìm mục tiêu từ dữ liệu đấu thầu công khai", "07-trinh-sat-phat-hien.html"),
                ("Cần xác định thiệt hại, giám định, định giá", "08-dieu-tra-chung-minh.html"),
                ("Đối tượng khai \"làm đúng quy trình\", \"không hưởng lợi\"", "08-dieu-tra-chung-minh.html"),
                ("Thiết bị y tế, vật tư, hóa chất, thuốc, máy đặt", "09-linh-vuc-y-te.html"),
                ("Thiết bị dạy học, suất ăn bán trú, sách, sửa trường", "10-linh-vuc-giao-duc.html"),
                ("Lễ hội, sự kiện, tu bổ di tích, tượng đài, bảo tàng", "11-linh-vuc-van-hoa.html"),
                ("Giải đấu, dinh dưỡng vận động viên, sân bãi, thiết bị", "12-linh-vuc-the-thao.html"),
                ("Xúc tiến du lịch, hội chợ, truyền thông, khảo sát", "13-linh-vuc-du-lich.html"),
                ("Quỹ bảo hiểm y tế, mua sắm ngành bảo hiểm", "14-linh-vuc-bao-hiem.html"),
                ("Công trình xây dựng, khối lượng khống", "15-linh-vuc-xay-dung-giao-thong.html"),
                ("Tra dấu hiệu nghi vấn theo từng khâu", "phu-luc/PL-B-bo-chi-bao-nghi-van.html"),
                ("Lập danh mục tài liệu cần thu thập", "phu-luc/PL-C-danh-muc-tai-lieu-can-thu-thap.html"),
                ("Chuẩn bị câu hỏi lấy lời khai", "phu-luc/PL-E-cau-hoi-lay-loi-khai.html"),
                ("Tra ngưỡng định lượng, hạn mức, thời hạn", "phu-luc/PL-H-bang-tra-hai-thoi-ky.html"),
            ],
        },
    },
}


def ten_bo() -> str:
    return os.environ.get("BO", MAC_DINH)


def lay(bo: str = "") -> dict:
    bo = bo or ten_bo()
    if bo not in CAU_HINH:
        sys.exit(f"Bo tai lieu khong xac dinh: {bo}. Cac bo hien co: {', '.join(CAU_HINH)}")
    return CAU_HINH[bo]


def thu_muc(bo: str = "") -> Path:
    bo = bo or ten_bo()
    lay(bo)
    return ROOT / bo


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Cach dung: bo_tai_lieu.py <BO> <khoa>")
    print(lay(sys.argv[1])[sys.argv[2]])
