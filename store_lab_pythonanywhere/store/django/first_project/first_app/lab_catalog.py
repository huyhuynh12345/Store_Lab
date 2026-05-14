"""Danh mục Lab 01-08 tích hợp vào trang store."""

LABS = [
    {
        "no": "01",
        "title": "HTML",
        "subtitle": "Cấu trúc trang, thẻ HTML và bố cục cơ bản.",
        "icon": "</>",
        "tone": "green",
        "featured_slug": "lab01-bai3",
        "exercises": [
            {"slug": "lab01-bai3", "label": "Lab1_3", "path": "labs/Lab01/Vi_du/lab1_bai3.html"},
            {"slug": "lab01-bai4", "label": "Lab1_4", "path": "labs/Lab01/Vi_du/lab1_bai4.html"},
        ],
    },
    {
        "no": "02",
        "title": "Table & List",
        "subtitle": "Danh sách, bảng dữ liệu và trình bày nội dung.",
        "icon": "▦",
        "tone": "lime",
        "featured_slug": "lab02-bai1",
        "exercises": [
            {"slug": "lab02-bai1", "label": "Lab2_1", "path": "labs/Lab02/lab02_khung_table.html"},
            {"slug": "lab02-bai2", "label": "Lab2_2", "path": "labs/Lab02/lab02_bai2.html"},
            {"slug": "lab02-bai3", "label": "Lab2_3", "path": "labs/Lab02/lab02_bai3.html"},
        ],
    },
    {
        "no": "03",
        "title": "Frame & Form",
        "subtitle": "Form nhập liệu, khung giao diện và xử lý dữ liệu cơ bản.",
        "icon": "□",
        "tone": "teal",
        "featured_slug": "lab03-bai1",
        "exercises": [
            {"slug": "lab03-bai1", "label": "Lab3_1", "path": "labs/Lab03/Lab03/Vi_du_Lab01/lab03_bai1.html"},
            {"slug": "lab03-bai2", "label": "Lab3_2", "path": "labs/Lab03/Lab03/Vi_du_Lab01/lab03_bai2.html"},
            {"slug": "lab03-bai3", "label": "Lab3_3", "path": "labs/Lab03/Lab03/Vi_du_Lab01/index.html"},
        ],
    },
    {
        "no": "04",
        "title": "CSS cơ bản",
        "subtitle": "Selector, box model, màu sắc và định dạng giao diện.",
        "icon": "{}",
        "tone": "emerald",
        "featured_slug": "lab04-bai1",
        "exercises": [
            {"slug": "lab04-bai1", "label": "Lab4_1", "path": "labs/Lab04/Lab04/Vi_du/lab04_bai1.html"},
            {"slug": "lab04-bai2", "label": "Lab4_2", "path": "labs/Lab04/Lab04/Vi_du/lab04_bai2.html"},
            {"slug": "lab04-bai3", "label": "Lab4_3", "path": "labs/Lab04/Lab04/Vi_du/lab04_bai3.html"},
        ],
    },
    {
        "no": "05",
        "title": "Các thuộc tính CSS",
        "subtitle": "Menu, layout sản phẩm, hình ảnh và style nâng cao.",
        "icon": "🎨",
        "tone": "olive",
        "featured_slug": "lab05-bai1",
        "exercises": [
            {"slug": "lab05-bai1", "label": "Lab5_1", "path": "labs/Lab05/Lab05/Vi_du/index.html"},
            {"slug": "lab05-bai2", "label": "Lab5_2", "path": "labs/Lab05/Lab05/Bai_2/lab05_menu.html"},
            {"slug": "lab05-bai3", "label": "Lab5_3", "path": "labs/Lab05/Lab05/Bai_2/index.html"},
        ],
    },
    {
        "no": "06",
        "title": "Layout responsive bằng CSS",
        "subtitle": "Menu responsive, grid và bố cục thích ứng thiết bị.",
        "icon": "↔",
        "tone": "mint",
        "featured_slug": "lab06-bai1",
        "exercises": [
            {"slug": "lab06-bai1", "label": "Lab6_1", "path": "labs/Lab06/Lab06/lab06_menu_responsive.html"},
            {"slug": "lab06-bai2", "label": "Lab6_2", "path": "labs/Lab06/Lab06/Bai_2_Minh_hoa_layout/lab06_bai2.html"},
            {"slug": "lab06-bai3", "label": "Lab6_3", "path": "labs/Lab06/Lab06/Bai_2_Minh_hoa_layout/lab06_bai3.html"},
        ],
    },
    {
        "no": "07",
        "title": "Javascript",
        "subtitle": "DOM, sự kiện và tương tác cơ bản trên giao diện.",
        "icon": "JS",
        "tone": "leaf",
        "featured_slug": "lab07-bai1",
        "exercises": [
            {"slug": "lab07-bai1", "label": "Lab7_1", "path": "labs/Lab07/Vi_du/index.html"},
            {"slug": "lab07-bai2", "label": "Lab7_2", "path": "labs/Lab07/demo_bai_2/index.html"},
        ],
    },
    {
        "no": "08",
        "title": "Javascript nâng cao",
        "subtitle": "JSON, slider, tự động chạy và hiệu ứng nâng cao.",
        "icon": "⚡",
        "tone": "forest",
        "featured_slug": "lab08-bai1",
        "exercises": [
            {"slug": "lab08-bai1", "label": "Lab8_1", "path": "labs/Lab08/lab08_json.html"},
            {"slug": "lab08-bai2", "label": "Lab8_2", "path": "labs/Lab08/lab08_slider.html"},
            {"slug": "lab08-bai3", "label": "Lab8_3", "path": "labs/Lab08/lab08_slider_auto.html"},
        ],
    },
]


def find_exercise(slug):
    for lab in LABS:
        for exercise in lab["exercises"]:
            if exercise["slug"] == slug:
                return lab, exercise
    return None, None
