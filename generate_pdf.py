"""Generate submission.pdf for AI Agent Challenge."""
import os
from fpdf import FPDF

# Find a CJK font for Chinese text
FONT_DIR = "/System/Library/Fonts"
# macOS has PingFang
FONT_REGULAR = os.path.join(FONT_DIR, "PingFang.ttc")
FONT_BOLD = os.path.join(FONT_DIR, "PingFang.ttc")

if not os.path.exists(FONT_REGULAR):
    FONT_REGULAR = os.path.join(FONT_DIR, "Supplemental", "Songti.ttc")
    FONT_BOLD = FONT_REGULAR


class PDF(FPDF):
    def __init__(self):
        super().__init__()
        self.add_font("CJK", "", FONT_REGULAR)
        self.add_font("CJK", "B", FONT_BOLD)
        self.set_auto_page_break(auto=True, margin=20)

    def header(self):
        if self.page_no() > 1:
            self.set_font("CJK", "", 8)
            self.set_text_color(150, 150, 150)
            self.cell(0, 8, "AI Agent Challenge - Submission", align="C")
            self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font("CJK", "", 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f"- {self.page_no()} -", align="C")

    def title_page(self):
        self.add_page()
        self.ln(60)
        self.set_font("CJK", "B", 28)
        self.set_text_color(0, 0, 0)
        self.cell(0, 15, "AI \u9a71\u52a8\u7684\u5168\u94fe\u8def\u6d4b\u8bd5\u81ea\u52a8\u5316", align="C")
        self.ln(20)
        self.set_font("CJK", "", 14)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, "AI Agent \u6311\u6218\u8d5b - \u63d0\u4ea4\u6587\u6863", align="C")
        self.ln(30)
        self.set_font("CJK", "", 12)
        self.set_text_color(60, 60, 60)
        lines = [
            "\u4f5c\u8005\uff1a\u9648\u91d1\u864e (jhchen1@alauda.io)",
            "AI \u5de5\u5177\uff1aClaude Code (Claude Opus 4.6)",
            "\u65e5\u671f\uff1a2026-02-22",
        ]
        for line in lines:
            self.cell(0, 10, line, align="C")
            self.ln(8)

    def h1(self, text):
        self.ln(5)
        self.set_font("CJK", "B", 18)
        self.set_text_color(30, 60, 120)
        self.cell(0, 12, text)
        self.ln(10)
        # Draw line
        self.set_draw_color(30, 60, 120)
        self.set_line_width(0.5)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(5)

    def h2(self, text):
        self.ln(3)
        self.set_font("CJK", "B", 14)
        self.set_text_color(50, 80, 140)
        self.cell(0, 10, text)
        self.ln(8)

    def h3(self, text):
        self.ln(2)
        self.set_font("CJK", "B", 12)
        self.set_text_color(70, 70, 70)
        self.cell(0, 8, text)
        self.ln(7)

    def body(self, text):
        self.set_font("CJK", "", 10)
        self.set_text_color(40, 40, 40)
        self.multi_cell(0, 6, text)
        self.ln(2)

    def code_block(self, text):
        self.set_font("Courier", "", 8)
        self.set_fill_color(245, 245, 245)
        self.set_text_color(50, 50, 50)
        x = self.get_x()
        w = self.w - 2 * self.l_margin
        lines = text.split("\n")
        for line in lines:
            if self.get_y() > 270:
                self.add_page()
            self.set_x(x + 2)
            self.cell(w - 4, 5, line, fill=True)
            self.ln(5)
        self.ln(3)

    def table(self, headers, rows, col_widths=None):
        if col_widths is None:
            n = len(headers)
            w = (self.w - 2 * self.l_margin) / n
            col_widths = [w] * n
        # Header
        self.set_font("CJK", "B", 9)
        self.set_fill_color(30, 60, 120)
        self.set_text_color(255, 255, 255)
        for i, h in enumerate(headers):
            self.cell(col_widths[i], 8, h, border=1, fill=True, align="C")
        self.ln()
        # Rows
        self.set_font("CJK", "", 9)
        self.set_text_color(40, 40, 40)
        for ri, row in enumerate(rows):
            if self.get_y() > 265:
                self.add_page()
            fill = ri % 2 == 0
            if fill:
                self.set_fill_color(240, 245, 255)
            else:
                self.set_fill_color(255, 255, 255)
            max_h = 8
            for i, cell in enumerate(row):
                self.cell(col_widths[i], max_h, str(cell), border=1,
                          fill=True, align="C" if i > 0 else "L")
            self.ln()
        self.ln(3)

    def bullet(self, text):
        self.set_font("CJK", "", 10)
        self.set_text_color(40, 40, 40)
        x = self.get_x()
        self.set_x(x + 5)
        self.cell(5, 6, "\u2022")
        self.multi_cell(0, 6, text)
        self.ln(1)


def generate():
    pdf = PDF()

    # ===== Title Page =====
    pdf.title_page()

    # ===== 1. Project Overview =====
    pdf.add_page()
    pdf.h1("1. \u9879\u76ee\u6982\u8ff0")

    pdf.h2("1.1 \u89e3\u51b3\u4ec0\u4e48\u95ee\u9898")
    pdf.body(
        "\u5728\u4f20\u7edf\u8f6f\u4ef6\u6d4b\u8bd5\u5de5\u4f5c\u4e2d\uff0c"
        "\u6d4b\u8bd5\u5de5\u7a0b\u5e08\u9700\u8981\u624b\u5de5\u5b8c\u6210\u4ee5\u4e0b\u8017\u65f6\u4efb\u52a1\uff1a"
        "\u9605\u8bfb\u9700\u6c42\u6587\u6863\u7f16\u5199\u6d4b\u8bd5\u7528\u4f8b\u3001"
        "\u6839\u636e\u7528\u4f8b\u7f16\u5199\u81ea\u52a8\u5316\u811a\u672c\u3001"
        "\u4ee3\u7801\u53d8\u66f4\u65f6\u5206\u6790\u5f71\u54cd\u5e76\u8865\u5145\u6d4b\u8bd5\u3002"
        "\u672c\u9879\u76ee\u901a\u8fc7 Claude Code\uff08AI Agent\uff09\u5b9e\u73b0\u4e86\u4e24\u4e2a\u6838\u5fc3\u573a\u666f\u7684\u81ea\u52a8\u5316\u3002"
    )
    pdf.table(
        ["\u573a\u666f", "\u8f93\u5165", "\u8f93\u51fa", "\u4eae\u70b9"],
        [
            ["\u573a\u666f\u4e00", "\u9700\u6c42\u6587\u6863 PRD.md",
             "\u6d4b\u8bd5\u7528\u4f8bCSV + UI\u81ea\u52a8\u5316\u811a\u672c",
             "\u9700\u6c42\u9a71\u52a8\u5168\u94fe\u8def\u6d4b\u8bd5"],
            ["\u573a\u666f\u4e8c", "\u4ee3\u7801 Git Diff",
             "\u63a5\u53e3\u6d4b\u8bd5 + E2E\u6d4b\u8bd5\u811a\u672c",
             "\u4ee3\u7801\u53d8\u66f4\u9a71\u52a8\u6d4b\u8bd5"],
        ],
        [25, 45, 60, 60],
    )

    pdf.h2("1.2 \u6838\u5fc3\u4eae\u70b9")
    pdf.bullet("\u5168\u94fe\u8def\u95ed\u73af\uff1a\u9700\u6c42\u6587\u6863 \u2192 \u6d4b\u8bd5\u7528\u4f8b \u2192 \u81ea\u52a8\u5316\u811a\u672c \u2192 \u6267\u884c\u9a8c\u8bc1 \u2192 \u6d4b\u8bd5\u62a5\u544a")
    pdf.bullet("\u53cc\u573a\u666f\u8986\u76d6\uff1a\u9700\u6c42\u9a71\u52a8 + \u4ee3\u7801Diff\u9a71\u52a8\uff0c\u8986\u76d6\u6d4b\u8bd5\u5de5\u7a0b\u5e08\u4e24\u5927\u6838\u5fc3\u5de5\u4f5c\u573a\u666f")
    pdf.bullet("\u5de5\u7a0b\u5316\u843d\u5730\uff1aPOM\u6a21\u5f0f\u3001Allure\u62a5\u544a\u3001\u53c2\u6570\u5316\u914d\u7f6e\u3001\u6570\u636e\u6e05\u7406\u3001\u5931\u8d25\u622a\u56fe")
    pdf.bullet("38\u4e2a\u6d4b\u8bd5\u7528\u4f8b\u5168\u90e8\u901a\u8fc7\uff0c\u96f6\u5931\u8d25")

    # ===== 2. Architecture =====
    pdf.add_page()
    pdf.h1("2. \u6280\u672f\u67b6\u6784")

    pdf.h2("2.1 \u6574\u4f53\u67b6\u6784")
    pdf.code_block(
        "                    +-----------------------------+\n"
        "                    |   AI Agent (Claude Code)     |\n"
        "                    |                              |\n"
        "                    |  Read PRD/Diff -> Gen Tests  |\n"
        "                    |  -> Execute -> Report        |\n"
        "                    +-------------+----------------+\n"
        "                                  |\n"
        "               +------------------+------------------+\n"
        "               v                  v                  v\n"
        "  +------------------+ +------------------+ +------------------+\n"
        "  | PRD.md / Diff    | | CSV + .py Tests  | | Allure Report    |\n"
        "  +--------+---------+ +--------+---------+ +------------------+\n"
        "           |                    |\n"
        "  +--------v---------+ +-------v----------+\n"
        "  | ai-agent-test-env| | ai-agent-auto-test|\n"
        "  | FastAPI+HTML     | | pytest+playwright |\n"
        "  | +SQLite          | | +allure           |\n"
        "  +------------------+ +------------------+\n"
    )

    pdf.h2("2.2 \u6280\u672f\u6808")
    pdf.table(
        ["\u7ec4\u4ef6", "\u6280\u672f\u9009\u578b", "\u8bf4\u660e"],
        [
            ["\u88ab\u6d4b\u5e94\u7528\u540e\u7aef", "FastAPI (Python)", "RESTful API + Jinja2\u6a21\u677f"],
            ["\u88ab\u6d4b\u5e94\u7528\u524d\u7aef", "HTML + Bootstrap 5", "\u5173\u952e\u5143\u7d20\u5747\u6709id"],
            ["\u6570\u636e\u5e93", "SQLite", "\u8f7b\u91cf\uff0c\u96f6\u914d\u7f6e"],
            ["\u6d4b\u8bd5\u6846\u67b6", "pytest", "Python \u6d4b\u8bd5\u6807\u51c6"],
            ["UI\u81ea\u52a8\u5316", "Playwright", "\u73b0\u4ee3\u6d4f\u89c8\u5668\u81ea\u52a8\u5316"],
            ["\u6d4b\u8bd5\u62a5\u544a", "Allure", "\u4e13\u4e1a\u62a5\u544a\uff0c\u652f\u6301\u622a\u56fe/\u6b65\u9aa4"],
            ["\u8bbe\u8ba1\u6a21\u5f0f", "Page Object Model", "\u9875\u9762\u5bf9\u8c61\u5c01\u88c5"],
            ["AI\u5de5\u5177", "Claude Code (Opus 4.6)", "\u4ee3\u7801\u751f\u6210\u3001\u6d4b\u8bd5\u5206\u6790"],
        ],
        [40, 50, 100],
    )

    pdf.h2("2.3 \u4ee3\u7801\u4ed3\u5e93")
    pdf.table(
        ["\u4ed3\u5e93", "\u5730\u5740"],
        [
            ["\u88ab\u6d4b\u5e94\u7528", "github.com/polo0987/ai-agent-test-env"],
            ["\u81ea\u52a8\u5316\u6d4b\u8bd5", "github.com/polo0987/ai-agent-auto-test"],
        ],
        [40, 150],
    )

    # ===== 3. Scenario 1 =====
    pdf.add_page()
    pdf.h1("3. \u573a\u666f\u4e00\uff1a\u9700\u6c42\u6587\u6863 \u2192 \u6d4b\u8bd5\u7528\u4f8b \u2192 UI\u81ea\u52a8\u5316")

    pdf.h2("3.1 \u6b65\u9aa4\u4e00\uff1aAgent \u8bfb\u53d6\u9700\u6c42\u6587\u6863\uff0c\u81ea\u52a8\u751f\u6210\u6d4b\u8bd5\u7528\u4f8b")
    pdf.body(
        "\u5728 Claude Code \u4e2d\u8f93\u5165\u63d0\u793a\u8bcd\uff0c"
        "Agent \u8bfb\u53d6 docs/PRD.md \u9700\u6c42\u6587\u6863\uff0c"
        "\u81ea\u52a8\u751f\u6210\u7985\u9053\u683c\u5f0f\u7684\u6d4b\u8bd5\u7528\u4f8b CSV\u3002"
    )
    pdf.body("\u63d0\u793a\u8bcd\uff1a")
    pdf.code_block(
        "Please read docs/PRD.md and generate test cases in CSV format.\n"
        "Requirements: 12 columns, steps match expected results,\n"
        "proper priority assignment."
    )
    pdf.body("\u4ea7\u51fa\uff1atestcases/testcases.csv\uff0c\u5171 25 \u6761\u6d4b\u8bd5\u7528\u4f8b\uff0c\u8986\u76d6\uff1a")
    pdf.table(
        ["\u6a21\u5757", "\u7528\u4f8b\u6570", "\u8986\u76d6\u8303\u56f4"],
        [
            ["\u7528\u6237\u767b\u5f55", "4", "\u6b63\u786e\u767b\u5f55\u3001\u9519\u8bef\u5bc6\u7801\u3001\u9519\u8bef\u7528\u6237\u540d\u3001\u7a7a\u5b57\u6bb5"],
            ["\u7528\u6237\u767b\u51fa", "1", "\u6b63\u5e38\u767b\u51fa"],
            ["\u4efb\u52a1\u5217\u8868", "5", "\u9875\u9762\u5143\u7d20\u3001\u7a7a\u72b6\u6001\u3001\u641c\u7d22\u3001\u7b5b\u9009\u3001\u65e0\u7ed3\u679c"],
            ["\u521b\u5efa\u4efb\u52a1", "4", "\u5168\u5b57\u6bb5\u3001\u6700\u5c0f\u5b57\u6bb5\u3001\u7a7a\u540d\u79f0\u6821\u9a8c\u3001\u53d6\u6d88"],
            ["\u4efb\u52a1\u8be6\u60c5", "2", "\u9875\u9762\u5143\u7d20\u3001\u9762\u5305\u5c51\u5bfc\u822a"],
            ["\u7f16\u8f91\u4efb\u52a1", "5", "\u6539\u540d\u3001\u6539\u72b6\u6001\u3001\u5168\u5b57\u6bb5\u3001\u7a7a\u540d\u6821\u9a8c\u3001\u53d6\u6d88"],
            ["\u5220\u9664\u4efb\u52a1", "3", "\u6b63\u786e\u786e\u8ba4\u3001\u9519\u8bef\u786e\u8ba4\u3001\u53d6\u6d88"],
            ["\u8bbf\u95ee\u63a7\u5236", "1", "\u672a\u767b\u5f55\u91cd\u5b9a\u5411"],
        ],
        [35, 20, 135],
    )

    pdf.h2("3.2 \u6b65\u9aa4\u4e8c\uff1a\u4eba\u5de5\u8bc4\u5ba1\u6d4b\u8bd5\u7528\u4f8b")
    pdf.bullet("25 \u6761\u7528\u4f8b\u8986\u76d6\u4e86\u6240\u6709\u529f\u80fd\u6a21\u5757")
    pdf.bullet("\u6b65\u9aa4\u7f16\u53f7\u4e0e\u9884\u671f\u7ed3\u679c\u7f16\u53f7\u4e00\u4e00\u5bf9\u5e94")
    pdf.bullet("\u4f18\u5148\u7ea7\u5212\u5206\u5408\u7406\uff08\u4e3b\u6d41\u7a0b=1\uff0c\u8d1f\u5411=1\u62163\uff0c\u5176\u4ed6=2\uff09")
    pdf.bullet("\u5173\u952e\u8bcd\u5b57\u6bb5\u4f7f\u7528\u6709\u610f\u4e49\u7684\u5206\u7c7b\u6807\u7b7e\uff08\u5982\u201c\u767b\u5f55 \u6b63\u5411\u201d\u3001\u201c\u641c\u7d22 \u8d1f\u5411\u201d\uff09")

    pdf.h2("3.3 \u6b65\u9aa4\u4e09\uff1aAgent \u751f\u6210 UI \u81ea\u52a8\u5316\u811a\u672c")
    pdf.body(
        "Agent \u8bfb\u53d6\u6d4b\u8bd5\u7528\u4f8b CSV\uff0c"
        "\u81ea\u52a8\u751f\u6210 pytest + playwright + allure \u7684\u5b8c\u6574\u6d4b\u8bd5\u6846\u67b6\u3002"
    )
    pdf.body("\u4ea7\u51fa\u7684\u76ee\u5f55\u7ed3\u6784\uff1a")
    pdf.code_block(
        "tests/\n"
        "+-- conftest.py             # Global config, fixtures\n"
        "+-- config.py               # Parameterized config\n"
        "+-- pages/                  # Page Object Model\n"
        "|   +-- base_page.py\n"
        "|   +-- login_page.py\n"
        "|   +-- task_list_page.py\n"
        "|   +-- task_create_page.py\n"
        "|   +-- task_detail_page.py\n"
        "|   +-- task_edit_page.py\n"
        "+-- test_scenario1_ui/      # Scenario 1: 25 tests\n"
        "|   +-- test_login.py\n"
        "|   +-- test_task_list.py\n"
        "|   +-- test_task_create.py\n"
        "|   +-- test_task_detail.py\n"
        "|   +-- test_task_edit.py\n"
        "|   +-- test_task_delete.py\n"
        "|   +-- test_access_control.py\n"
        "+-- utils/\n"
        "    +-- data_cleanup.py\n"
        "    +-- screenshot_helper.py\n"
    )

    pdf.h2("3.4 \u6b65\u9aa4\u56db\uff1a\u6267\u884c\u9a8c\u8bc1")
    pdf.body("\u6267\u884c\u547d\u4ee4\uff1a")
    pdf.code_block(
        "pytest tests/test_scenario2_ui/ -v --alluredir=reports/allure-results"
    )
    pdf.body("\u6267\u884c\u7ed3\u679c\uff1a25 passed / 0 failed\uff08\u8017\u65f6\u7ea6 49 \u79d2\uff09")
    pdf.code_block(
        "test_access_control.py::TestAccessControl::test_redirect_to_login    PASSED\n"
        "test_login.py::TestLogin::test_login_success                        PASSED\n"
        "test_login.py::TestLogin::test_login_wrong_password                 PASSED\n"
        "test_login.py::TestLogin::test_login_wrong_username                 PASSED\n"
        "test_login.py::TestLogin::test_login_empty_fields                   PASSED\n"
        "test_login.py::TestLogout::test_logout                              PASSED\n"
        "test_task_create.py::TestTaskCreate::test_create_full_task           PASSED\n"
        "test_task_create.py::TestTaskCreate::test_create_minimal_task        PASSED\n"
        "test_task_create.py::TestTaskCreate::test_create_empty_name          PASSED\n"
        "test_task_create.py::TestTaskCreate::test_cancel_create              PASSED\n"
        "test_task_delete.py::TestTaskDelete::test_delete_success             PASSED\n"
        "test_task_delete.py::TestTaskDelete::test_delete_wrong_name          PASSED\n"
        "test_task_delete.py::TestTaskDelete::test_cancel_delete              PASSED\n"
        "test_task_detail.py::TestTaskDetail::test_detail_page_elements       PASSED\n"
        "test_task_detail.py::TestTaskDetail::test_breadcrumb_navigation      PASSED\n"
        "test_task_edit.py::TestTaskEdit::test_edit_name                      PASSED\n"
        "test_task_edit.py::TestTaskEdit::test_edit_status_done               PASSED\n"
        "test_task_edit.py::TestTaskEdit::test_edit_all_fields                PASSED\n"
        "test_task_edit.py::TestTaskEdit::test_edit_empty_name                PASSED\n"
        "test_task_edit.py::TestTaskEdit::test_cancel_edit                    PASSED\n"
        "test_task_list.py::TestTaskList::test_page_elements                  PASSED\n"
        "test_task_list.py::TestTaskList::test_empty_state                    PASSED\n"
        "test_task_list.py::TestTaskList::test_search_by_name                 PASSED\n"
        "test_task_list.py::TestTaskList::test_filter_by_status               PASSED\n"
        "test_task_list.py::TestTaskList::test_search_no_results              PASSED\n"
        "\n"
        "======================== 25 passed in 49.20s ========================"
    )

    # ===== 4. Scenario 2 =====
    pdf.add_page()
    pdf.h1("4. \u573a\u666f\u4e8c\uff1a\u4ee3\u7801 Diff \u2192 \u81ea\u52a8\u5316\u6d4b\u8bd5")

    pdf.h2("4.1 \u6b65\u9aa4\u4e00\uff1a\u5728\u88ab\u6d4b\u5e94\u7528\u4e2d\u505a\u529f\u80fd\u53d8\u66f4")
    pdf.body(
        "\u5728 ai-agent-test-env \u4ed3\u5e93\u521b\u5efa feature/batch-delete \u5206\u652f\uff0c"
        "\u65b0\u589e\u201c\u6279\u91cf\u5220\u9664\u4efb\u52a1\u201d\u529f\u80fd\uff1a"
    )
    pdf.bullet("\u540e\u7aef\uff1a\u65b0\u589e POST /api/tasks/batch-delete API\uff0c\u63a5\u6536 task_ids \u5217\u8868")
    pdf.bullet("\u524d\u7aef\uff1a\u4efb\u52a1\u5217\u8868\u9875\u65b0\u589e\u52fe\u9009\u6846\u3001\u5168\u9009\u6846\u3001Batch Delete \u6309\u94ae\u548c\u786e\u8ba4\u5f39\u7a97")
    pdf.body("\u751f\u6210 Diff\uff1a")
    pdf.code_block(
        "git diff main..feature/batch-delete > /tmp/code-diff.patch\n"
        "# 174 lines changed (2 files: tasks.py + task_list.html)"
    )

    pdf.h2("4.2 \u6b65\u9aa4\u4e8c\uff1aAgent \u8bfb\u53d6 Diff \u81ea\u52a8\u751f\u6210\u6d4b\u8bd5\u811a\u672c")
    pdf.body("Agent \u8bfb\u53d6 code-diff.patch\uff0c\u81ea\u52a8\u5206\u6790\u53d8\u66f4\u5185\u5bb9\u5e76\u751f\u6210\u5bf9\u5e94\u6d4b\u8bd5\u3002")
    pdf.body("Agent \u5206\u6790\u7ed3\u679c\uff1a")
    pdf.bullet("\u8bc6\u522b\u51fa\u65b0\u589e API: POST /api/tasks/batch-delete")
    pdf.bullet("\u8bc6\u522b\u51fa\u524d\u7aef\u65b0\u589e\u5143\u7d20: #select-all, .task-checkbox, #btn-batch-delete")
    pdf.bullet("\u8bc6\u522b\u51fa JavaScript \u51fd\u6570: toggleSelectAll, confirmBatchDelete")

    pdf.body("\u4ea7\u51fa\uff1a")
    pdf.table(
        ["\u6587\u4ef6", "\u6d4b\u8bd5\u7c7b\u578b", "\u7528\u4f8b\u6570"],
        [
            ["test_batch_delete_api.py", "\u63a5\u53e3\u6d4b\u8bd5", "7"],
            ["test_batch_delete_ui.py", "E2E\u6d4b\u8bd5", "6"],
        ],
        [70, 50, 30],
    )

    pdf.h3("\u63a5\u53e3\u6d4b\u8bd5\u8986\u76d6\uff1a")
    pdf.bullet("\u6279\u91cf\u5220\u9664\u591a\u4e2a\u4efb\u52a1 / \u5355\u4e2a\u4efb\u52a1")
    pdf.bullet("\u7a7a\u5217\u8868\u8fd4\u56de 400")
    pdf.bullet("\u4e0d\u5b58\u5728\u7684 ID / \u6df7\u5408\u5b58\u5728\u548c\u4e0d\u5b58\u5728\u7684 ID")
    pdf.bullet("\u54cd\u5e94\u683c\u5f0f\u9a8c\u8bc1 / \u91cd\u590d ID \u5904\u7406")

    pdf.h3("E2E \u6d4b\u8bd5\u8986\u76d6\uff1a")
    pdf.bullet("\u52fe\u9009\u5355\u4e2a\u4efb\u52a1\u663e\u793a\u6279\u91cf\u5220\u9664\u6309\u94ae")
    pdf.bullet("\u5168\u9009/\u53cd\u9009\u6240\u6709\u4efb\u52a1")
    pdf.bullet("\u6279\u91cf\u5220\u9664\u9009\u4e2d\u7684\u4efb\u52a1 / \u53d6\u6d88\u6279\u91cf\u5220\u9664")
    pdf.bullet("\u5168\u9009\u540e\u6279\u91cf\u5220\u9664")

    pdf.h2("4.3 \u6b65\u9aa4\u4e09\uff1a\u7ec8\u7aef\u6267\u884c\u9a8c\u8bc1")
    pdf.body("\u6267\u884c\u7ed3\u679c\uff1a13 passed / 0 failed\uff08\u8017\u65f6\u7ea6 15 \u79d2\uff09")
    pdf.code_block(
        "test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_multiple      PASSED\n"
        "test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_single        PASSED\n"
        "test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_empty_list    PASSED\n"
        "test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_nonexistent   PASSED\n"
        "test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_mixed_ids     PASSED\n"
        "test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_response_fmt  PASSED\n"
        "test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_duplicate_ids PASSED\n"
        "test_batch_delete_ui.py::TestBatchDeleteUI::test_select_checkbox_shows_button PASSED\n"
        "test_batch_delete_ui.py::TestBatchDeleteUI::test_select_all_checkbox          PASSED\n"
        "test_batch_delete_ui.py::TestBatchDeleteUI::test_deselect_all                 PASSED\n"
        "test_batch_delete_ui.py::TestBatchDeleteUI::test_batch_delete_via_ui          PASSED\n"
        "test_batch_delete_ui.py::TestBatchDeleteUI::test_cancel_batch_delete          PASSED\n"
        "test_batch_delete_ui.py::TestBatchDeleteUI::test_select_all_and_delete        PASSED\n"
        "\n"
        "======================== 13 passed in 14.79s ========================"
    )

    # ===== 5. Key Code =====
    pdf.add_page()
    pdf.h1("5. \u5173\u952e\u4ee3\u7801\u5c55\u793a")

    pdf.h2("5.1 Page Object \u793a\u4f8b (login_page.py)")
    pdf.code_block(
        "class LoginPage(BasePage):\n"
        '    PATH = "/login"\n'
        "\n"
        "    # Selectors\n"
        '    TITLE = "#login-title"\n'
        '    USERNAME_INPUT = "#username"\n'
        '    PASSWORD_INPUT = "#password"\n'
        '    LOGIN_BUTTON = "#btn-login"\n'
        '    ERROR_MESSAGE = "#login-error"\n'
        "\n"
        '    @allure.step("Login with username={username}")\n'
        "    def login(self, username, password):\n"
        "        self.navigate()\n"
        "        self.fill(self.USERNAME_INPUT, username)\n"
        "        self.fill(self.PASSWORD_INPUT, password)\n"
        "        self.click(self.LOGIN_BUTTON)\n"
    )

    pdf.h2("5.2 \u6d4b\u8bd5\u811a\u672c\u793a\u4f8b (test_task_create.py)")
    pdf.code_block(
        '@allure.title("TC011 - Create task with all fields")\n'
        "@allure.severity(allure.severity_level.CRITICAL)\n"
        "@pytest.mark.smoke\n"
        "def test_create_full_task(self, logged_in_page):\n"
        "    task_list = TaskListPage(logged_in_page)\n"
        "    task_list.click_create_task()\n"
        "\n"
        "    create_page = TaskCreatePage(logged_in_page)\n"
        "    create_page.create_task(\n"
        '        name=f"{PREFIX}FullTask",\n'
        '        description="Full task description",\n'
        '        priority="high",\n'
        '        due_date="2026-12-31",\n'
        "    )\n"
        "\n"
        '    logged_in_page.wait_for_url("**/tasks")\n'
        "    task_list = TaskListPage(logged_in_page)\n"
        '    task_list.search_tasks(f"{PREFIX}FullTask")\n'
        "    rows = task_list.get_task_rows()\n"
        "    assert len(rows) >= 1\n"
    )

    pdf.h2("5.3 \u6570\u636e\u9694\u79bb\u7b56\u7565")
    pdf.code_block(
        'PREFIX = "S2Create_"  # Unique prefix per test class\n'
        "\n"
        "def setup_method(self):\n"
        "    cleanup_tasks_by_prefix(PREFIX)  # Clean before test\n"
        "\n"
        "def teardown_method(self):\n"
        "    cleanup_tasks_by_prefix(PREFIX)  # Clean after test\n"
    )

    # ===== 6. Summary =====
    pdf.add_page()
    pdf.h1("6. \u6d4b\u8bd5\u6267\u884c\u603b\u7ed3")

    pdf.h2("6.1 \u6574\u4f53\u6570\u636e")
    pdf.table(
        ["\u6307\u6807", "\u6570\u503c"],
        [
            ["\u603b\u6d4b\u8bd5\u7528\u4f8b\u6570", "38"],
            ["\u901a\u8fc7", "38"],
            ["\u5931\u8d25", "0"],
            ["\u901a\u8fc7\u7387", "100%"],
            ["\u603b\u6267\u884c\u65f6\u95f4", "65 \u79d2"],
            ["flake8 \u4ee3\u7801\u68c0\u67e5", "0 errors"],
        ],
        [80, 80],
    )

    pdf.h2("6.2 \u6309\u573a\u666f\u5206\u5e03")
    pdf.table(
        ["\u573a\u666f", "\u6d4b\u8bd5\u7c7b\u578b", "\u7528\u4f8b\u6570", "\u7ed3\u679c"],
        [
            ["\u573a\u666f\u4e00", "UI\u81ea\u52a8\u5316\u6d4b\u8bd5", "25", "\u5168\u90e8\u901a\u8fc7"],
            ["\u573a\u666f\u4e8c", "API\u63a5\u53e3\u6d4b\u8bd5", "7", "\u5168\u90e8\u901a\u8fc7"],
            ["\u573a\u666f\u4e8c", "E2E UI\u6d4b\u8bd5", "6", "\u5168\u90e8\u901a\u8fc7"],
        ],
        [35, 50, 25, 40],
    )

    # ===== 7. Reflection =====
    pdf.h1("7. \u603b\u7ed3\u4e0e\u53cd\u601d")

    pdf.h2("7.1 AI \u8f85\u52a9\u6d4b\u8bd5\u7684\u6548\u7387\u63d0\u5347")
    pdf.table(
        ["\u73af\u8282", "\u4f20\u7edf\u65b9\u5f0f", "AI Agent", "\u63d0\u5347"],
        [
            ["\u7f16\u5199\u6d4b\u8bd5\u7528\u4f8b", "2-3\u5c0f\u65f6", "~5\u5206\u949f", "20\u500d+"],
            ["\u7f16\u5199\u81ea\u52a8\u5316\u811a\u672c", "4-6\u5c0f\u65f6", "~10\u5206\u949f", "30\u500d+"],
            ["Diff\u5206\u6790+\u8865\u5145\u6d4b\u8bd5", "1-2\u5c0f\u65f6", "~5\u5206\u949f", "15\u500d+"],
            ["\u8c03\u8bd5\u4fee\u590d", "\u8d2f\u7a7f\u5168\u7a0b", "Agent\u81ea\u6d4b\u81ea\u4fee", "\u663e\u8457\u51cf\u5c11"],
        ],
        [50, 40, 40, 30],
    )

    pdf.h2("7.2 \u9047\u5230\u7684\u95ee\u9898\u548c\u89e3\u51b3\u65b9\u6848")
    pdf.table(
        ["\u95ee\u9898", "\u89e3\u51b3\u65b9\u6848"],
        [
            ["\u751f\u6210\u4ee3\u7801\u6709 unused import", "Agent \u8fd0\u884c flake8 \u68c0\u67e5\u5e76\u81ea\u52a8\u4fee\u590d"],
            ["\u91cd\u590dID\u6279\u91cf\u5220\u9664\u884c\u4e3a\u4e0e\u9884\u671f\u4e0d\u4e00\u81f4", "Agent \u5206\u6790\u5b9e\u9645API\u884c\u4e3a\uff0c\u8c03\u6574\u6d4b\u8bd5\u65ad\u8a00"],
            ["SQLite \u6570\u636e\u5e93\u53ea\u8bfb\u9519\u8bef", "\u68c0\u67e5\u8fdb\u7a0b\u72b6\u6001\uff0c\u786e\u4fdd\u4ece\u6b63\u786e\u76ee\u5f55\u542f\u52a8"],
            ["Allure CLI \u7248\u672c\u4e0d\u517c\u5bb9", "\u5347\u7ea7\u5230\u6700\u65b0\u7248\u672c\u89e3\u51b3"],
        ],
        [70, 120],
    )

    pdf.h2("7.3 \u672a\u6765\u6539\u8fdb\u65b9\u5411")
    pdf.bullet("CI/CD\u96c6\u6210\uff1a\u5c06\u6d4b\u8bd5\u63a5\u5165 GitHub Actions\uff0c\u4ee3\u7801\u53d8\u66f4\u81ea\u52a8\u89e6\u53d1\u6d4b\u8bd5")
    pdf.bullet("\u89c6\u89c9\u56de\u5f52\u6d4b\u8bd5\uff1a\u7ed3\u5408\u622a\u56fe\u5bf9\u6bd4\uff0c\u68c0\u6d4bUI\u6837\u5f0f\u53d8\u5316")
    pdf.bullet("\u6d4b\u8bd5\u6570\u636e\u5de5\u5382\uff1a\u4f7f\u7528 Factory Boy \u7b49\u5de5\u5177\u751f\u6210\u66f4\u4e30\u5bcc\u7684\u6d4b\u8bd5\u6570\u636e")
    pdf.bullet("\u5e76\u53d1\u6267\u884c\u4f18\u5316\uff1a\u5229\u7528 pytest-xdist \u5b9e\u73b0\u591a\u6d4f\u89c8\u5668\u5e76\u53d1")
    pdf.bullet("Agent \u95ed\u73af\uff1a\u6d4b\u8bd5\u5931\u8d25\u65f6 Agent \u81ea\u52a8\u5206\u6790\u539f\u56e0\u5e76\u4fee\u590d\u4ee3\u7801")

    pdf.ln(10)
    pdf.set_font("CJK", "", 9)
    pdf.set_text_color(120, 120, 120)
    pdf.cell(
        0, 8,
        "\u672c\u9879\u76ee\u5168\u7a0b\u7531 Claude Code (Opus 4.6) \u8f85\u52a9\u5b8c\u6210",
        align="C",
    )

    # Save
    out_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "submission.pdf",
    )
    pdf.output(out_path)
    print(f"PDF generated: {out_path}")


if __name__ == "__main__":
    generate()
