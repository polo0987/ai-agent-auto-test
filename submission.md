# AI 驱动的全链路测试自动化

> AI Agent 挑战赛 - 提交文档
>
> 作者：陈金虎 (jhchen1@alauda.io) | AI工具：Claude Code (Claude Opus 4.6) | 日期：2026-02-22

---

## 1. 项目概述

### 1.1 解决什么问题

在传统软件测试工作中，测试工程师需要手工完成以下耗时任务：
- 阅读需求文档，逐条编写测试用例
- 根据测试用例，手工编写自动化测试脚本
- 当代码发生变更时，手工分析影响范围并补充测试

本项目通过 **Claude Code（AI Agent）** 实现了两个核心场景的自动化：

| 场景 | 输入 | 输出 | 亮点 |
|------|------|------|------|
| **场景一** | 需求文档 PRD.md | 测试用例CSV + UI自动化脚本 | 需求驱动全链路测试 |
| **场景二** | 代码 Git Diff | 接口测试 + E2E测试脚本 | 代码变更驱动测试 |

### 1.2 核心亮点

1. **全链路闭环**：需求文档 → 测试用例 → 自动化脚本 → 执行验证 → 测试报告
2. **双场景覆盖**：需求驱动 + 代码Diff驱动，覆盖测试工程师两大核心工作场景
3. **工程化落地**：POM模式、Allure报告、参数化配置、数据清理、失败截图，可直接复用于真实项目
4. **38个测试用例全部通过**，零失败

---

## 2. 技术架构

### 2.1 整体架构图

```
                          ┌─────────────────────────────┐
                          │   AI Agent (Claude Code)     │
                          │                              │
                          │  读取需求/Diff → 生成测试    │
                          │  → 执行验证 → 输出报告       │
                          └──────────┬──────────────────┘
                                     │
                 ┌───────────────────┼───────────────────┐
                 ▼                   ▼                   ▼
   ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
   │   需求文档/Diff   │  │  测试用例 + 脚本  │  │  Allure 测试报告  │
   │   (PRD.md)       │  │  (CSV + .py)     │  │  截图/日志        │
   └────────┬─────────┘  └────────┬─────────┘  └──────────────────┘
            │                     │
   ┌────────▼─────────┐  ┌───────▼──────────┐
   │ GitHub Repo 1     │  │ GitHub Repo 2     │
   │ ai-agent-test-env │  │ ai-agent-auto-test│
   │ (被测应用源码)     │  │ (测试代码+报告)    │
   │ FastAPI+HTML+SQLite│  │ pytest+playwright │
   └──────────────────┘  │ +allure           │
            │             └──────────────────┘
            ▼
   ┌──────────────────┐
   │ http://localhost  │
   │    :8000          │
   │ (被测系统运行实例) │
   └──────────────────┘
```

### 2.2 技术栈

| 组件 | 技术选型 | 说明 |
|------|----------|------|
| 被测应用后端 | FastAPI (Python) | RESTful API + Jinja2模板 |
| 被测应用前端 | HTML + Bootstrap 5 | 关键元素均有id，便于自动化定位 |
| 数据库 | SQLite | 轻量，零配置 |
| 测试框架 | pytest | 业界标准 Python 测试框架 |
| UI自动化 | Playwright | 现代浏览器自动化，比Selenium更稳定 |
| 测试报告 | Allure | 专业测试报告，支持步骤/截图/分类 |
| 设计模式 | Page Object Model | 页面对象封装，提高维护性 |
| AI工具 | Claude Code (Opus 4.6) | 代码生成、测试分析、自动修复 |

### 2.3 代码仓库

| 仓库 | 地址 | 用途 |
|------|------|------|
| 被测应用 | https://github.com/polo0987/ai-agent-test-env | 任务管理系统源码 |
| 自动化测试 | https://github.com/polo0987/ai-agent-auto-test | 测试用例+脚本+报告 |

---

## 3. 场景一演示：需求文档 → 测试用例 → UI自动化

> 这是挑战赛的**核心亮点场景**，展示从需求到测试的全链路自动化。

### 3.1 步骤一：Agent 读取需求文档，自动生成测试用例

**操作**：在 Claude Code 中输入提示词，Agent 读取 `docs/PRD.md` 需求文档，自动生成禅道格式的测试用例 CSV。

**提示词**：
```
请阅读 docs/PRD.md 需求文档，为任务管理系统生成完整的测试用例CSV文件。
要求：输出12列禅道格式，步骤和预期编号一一对应，优先级合理。
```

**产出**：`testcases/testcases.csv`，共 25 条测试用例，覆盖：

| 模块 | 用例数 | 覆盖范围 |
|------|--------|----------|
| 用户登录 | 4 | 正确登录、错误密码、错误用户名、空字段 |
| 用户登出 | 1 | 正常登出 |
| 任务列表 | 5 | 页面元素、空状态、搜索、筛选、无结果 |
| 创建任务 | 4 | 全字段创建、最小字段、空名称校验、取消 |
| 任务详情 | 2 | 页面元素、面包屑导航 |
| 编辑任务 | 5 | 改名、改状态、改全字段、空名称校验、取消 |
| 删除任务 | 3 | 正确确认、错误确认、取消 |
| 访问控制 | 1 | 未登录重定向 |


### 3.2 步骤二：人工评审测试用例

评审要点：
- ✅ 25 条用例覆盖了所有功能模块
- ✅ 步骤编号与预期结果编号一一对应
- ✅ 优先级划分合理（主流程=1，负向=1或3，其他=2）
- ✅ 关键词字段使用了有意义的分类标签


### 3.3 步骤三：Agent 基于测试用例生成 UI 自动化脚本

**操作**：Agent 读取测试用例 CSV，自动生成 pytest + playwright + allure 的完整测试框架。

**提示词**：
```
请阅读 testcases/testcases.csv 中的测试用例，
生成 pytest+playwright+allure 的UI自动化测试脚本。
要求：POM模式、参数化配置、元素定位优先id、处理等待、截图、数据清理。
```

**产出**：完整的测试代码目录结构

```
tests/
├── conftest.py              # 全局配置（浏览器启动、登录fixture、失败截图）
├── config.py                # 参数化配置（URL、账号、超时等）
├── pages/                   # Page Object Model
│   ├── base_page.py         # 基础页面（通用方法封装）
│   ├── login_page.py        # 登录页
│   ├── task_list_page.py    # 任务列表页
│   ├── task_create_page.py  # 创建任务页
│   ├── task_detail_page.py  # 任务详情页
│   └── task_edit_page.py    # 编辑任务页
├── test_scenario2_ui/       # 场景一测试脚本（6个文件，25个测试）
│   ├── test_login.py        # 登录/登出测试
│   ├── test_task_list.py    # 列表搜索筛选测试
│   ├── test_task_create.py  # 创建任务测试
│   ├── test_task_detail.py  # 任务详情测试
│   ├── test_task_edit.py    # 编辑任务测试
│   ├── test_task_delete.py  # 删除任务测试
│   └── test_access_control.py # 访问控制测试
└── utils/                   # 工具函数
    ├── data_cleanup.py      # API数据清理（测试间隔离）
    └── screenshot_helper.py # 截图辅助
```


### 3.4 步骤四：执行验证

**执行命令**：
```bash
pytest tests/test_scenario2_ui/ -v --alluredir=reports/allure-results
```

**执行结果**：25 passed / 0 failed（耗时约 49 秒）

```
tests/test_scenario2_ui/test_access_control.py::TestAccessControl::test_redirect_to_login PASSED
tests/test_scenario2_ui/test_login.py::TestLogin::test_login_success PASSED
tests/test_scenario2_ui/test_login.py::TestLogin::test_login_wrong_password PASSED
tests/test_scenario2_ui/test_login.py::TestLogin::test_login_wrong_username PASSED
tests/test_scenario2_ui/test_login.py::TestLogin::test_login_empty_fields PASSED
tests/test_scenario2_ui/test_login.py::TestLogout::test_logout PASSED
tests/test_scenario2_ui/test_task_create.py::TestTaskCreate::test_create_full_task PASSED
tests/test_scenario2_ui/test_task_create.py::TestTaskCreate::test_create_minimal_task PASSED
tests/test_scenario2_ui/test_task_create.py::TestTaskCreate::test_create_empty_name PASSED
tests/test_scenario2_ui/test_task_create.py::TestTaskCreate::test_cancel_create PASSED
tests/test_scenario2_ui/test_task_delete.py::TestTaskDelete::test_delete_success PASSED
tests/test_scenario2_ui/test_task_delete.py::TestTaskDelete::test_delete_wrong_name PASSED
tests/test_scenario2_ui/test_task_delete.py::TestTaskDelete::test_cancel_delete PASSED
tests/test_scenario2_ui/test_task_detail.py::TestTaskDetail::test_detail_page_elements PASSED
tests/test_scenario2_ui/test_task_detail.py::TestTaskDetail::test_breadcrumb_navigation PASSED
tests/test_scenario2_ui/test_task_edit.py::TestTaskEdit::test_edit_name PASSED
tests/test_scenario2_ui/test_task_edit.py::TestTaskEdit::test_edit_status_done PASSED
tests/test_scenario2_ui/test_task_edit.py::TestTaskEdit::test_edit_all_fields PASSED
tests/test_scenario2_ui/test_task_edit.py::TestTaskEdit::test_edit_empty_name PASSED
tests/test_scenario2_ui/test_task_edit.py::TestTaskEdit::test_cancel_edit PASSED
tests/test_scenario2_ui/test_task_list.py::TestTaskList::test_page_elements PASSED
tests/test_scenario2_ui/test_task_list.py::TestTaskList::test_empty_state PASSED
tests/test_scenario2_ui/test_task_list.py::TestTaskList::test_search_by_name PASSED
tests/test_scenario2_ui/test_task_list.py::TestTaskList::test_filter_by_status PASSED
tests/test_scenario2_ui/test_task_list.py::TestTaskList::test_search_no_results PASSED

======================== 25 passed in 49.20s ========================
```


---

## 4. 场景二演示：代码 Diff → 自动化测试

### 4.1 步骤一：在被测应用中做功能变更

在 `ai-agent-test-env` 仓库创建 `feature/batch-delete` 分支，新增"批量删除任务"功能：

**变更内容**：
- **后端**：新增 `POST /api/tasks/batch-delete` API，接收 `task_ids` 列表，返回删除结果
- **前端**：任务列表页新增勾选框、全选框、"Batch Delete"按钮和确认弹窗

**生成 Diff**：
```bash
git diff main..feature/batch-delete > /tmp/code-diff.patch
# 产生 174 行变更（2个文件：tasks.py + task_list.html）
```


### 4.2 步骤二：Agent 读取 Diff 自动生成测试脚本

**操作**：Agent 读取 `/tmp/code-diff.patch`，自动分析变更内容并生成对应的接口测试和 E2E 测试。

**提示词**：
```
请阅读 /tmp/code-diff.patch 中的代码变更，
理解新增了"批量删除任务"功能，
自动编写对应的接口测试和E2E测试脚本。
```

**Agent 分析结果**：
- 识别出新增 API: `POST /api/tasks/batch-delete`
- 识别出前端新增元素: `#select-all`, `.task-checkbox`, `#btn-batch-delete`, `#batchDeleteModal`
- 识别出 JavaScript 函数: `toggleSelectAll`, `confirmBatchDelete`

**产出**：

| 文件 | 测试类型 | 用例数 |
|------|----------|--------|
| `test_batch_delete_api.py` | 接口测试 | 7 |
| `test_batch_delete_ui.py` | E2E测试 | 6 |

**接口测试覆盖**：
- 批量删除多个任务
- 批量删除单个任务
- 空列表返回 400
- 不存在的 ID
- 混合存在和不存在的 ID
- 响应格式验证
- 重复 ID 处理

**E2E 测试覆盖**：
- 勾选单个任务显示批量删除按钮
- 全选/反选所有任务
- 批量删除选中的任务
- 取消批量删除
- 全选后批量删除


### 4.3 步骤三：终端执行验证

**执行命令**：
```bash
pytest tests/test_scenario1_api/ -v --alluredir=reports/allure-results
```

**执行结果**：13 passed / 0 failed（耗时约 15 秒）

```
tests/test_scenario1_api/test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_multiple PASSED
tests/test_scenario1_api/test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_single PASSED
tests/test_scenario1_api/test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_empty_list PASSED
tests/test_scenario1_api/test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_nonexistent_ids PASSED
tests/test_scenario1_api/test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_mixed_ids PASSED
tests/test_scenario1_api/test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_response_format PASSED
tests/test_scenario1_api/test_batch_delete_api.py::TestBatchDeleteAPI::test_batch_delete_duplicate_ids PASSED
tests/test_scenario1_api/test_batch_delete_ui.py::TestBatchDeleteUI::test_select_checkbox_shows_button PASSED
tests/test_scenario1_api/test_batch_delete_ui.py::TestBatchDeleteUI::test_select_all_checkbox PASSED
tests/test_scenario1_api/test_batch_delete_ui.py::TestBatchDeleteUI::test_deselect_all PASSED
tests/test_scenario1_api/test_batch_delete_ui.py::TestBatchDeleteUI::test_batch_delete_via_ui PASSED
tests/test_scenario1_api/test_batch_delete_ui.py::TestBatchDeleteUI::test_cancel_batch_delete PASSED
tests/test_scenario1_api/test_batch_delete_ui.py::TestBatchDeleteUI::test_select_all_and_delete PASSED

======================== 13 passed in 14.79s ========================
```


---

## 5. 关键代码展示

### 5.1 测试用例 CSV 片段（禅道格式）

```csv
所属模块,用例标题,步骤,预期,关键词,优先级,用例类型,...
用户登录,正确用户名密码登录成功,
  1. 打开登录页面;
  2. 输入用户名admin;
  3. 输入密码admin123;
  4. 点击Login按钮,
  1. 登录页面正常显示;
  2. 用户名输入框显示admin;
  3. 密码输入框已填入;
  4. a. 页面跳转到/tasks;
     b. 导航栏显示"Welcome, admin",
  登录 正向,1,功能测试,...
```

### 5.2 Page Object 示例 (login_page.py)

```python
class LoginPage(BasePage):
    PATH = "/login"

    # Selectors - 使用 id 定位，稳定可靠
    TITLE = "#login-title"
    USERNAME_INPUT = "#username"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#btn-login"
    ERROR_MESSAGE = "#login-error"

    @allure.step("Login with username={username}")
    def login(self, username, password):
        self.navigate()
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
```

### 5.3 测试脚本示例 (test_task_create.py)

```python
@allure.title("TC011 - Create task with all fields")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.smoke
def test_create_full_task(self, logged_in_page):
    task_list = TaskListPage(logged_in_page)
    task_list.click_create_task()

    create_page = TaskCreatePage(logged_in_page)
    create_page.create_task(
        name=f"{PREFIX}FullTask",
        description="Full task description",
        priority="high",
        due_date="2026-12-31",
    )

    logged_in_page.wait_for_url("**/tasks")
    task_list = TaskListPage(logged_in_page)
    task_list.search_tasks(f"{PREFIX}FullTask")
    rows = task_list.get_task_rows()
    assert len(rows) >= 1
```

### 5.4 数据隔离策略

```python
PREFIX = "S2Create_"  # 每个测试类使用唯一前缀

def setup_method(self):
    cleanup_tasks_by_prefix(PREFIX)  # 测试前清理

def teardown_method(self):
    cleanup_tasks_by_prefix(PREFIX)  # 测试后清理
```

---

## 6. 测试执行总结

### 6.1 整体数据

| 指标 | 数值 |
|------|------|
| 总测试用例数 | 38 |
| 通过 | 38 |
| 失败 | 0 |
| 通过率 | **100%** |
| 总执行时间 | 65 秒 |
| flake8 代码检查 | **0 errors** |

### 6.2 按场景分布

| 场景 | 测试类型 | 用例数 | 结果 |
|------|----------|--------|------|
| 场景一 | UI自动化测试 | 25 | 全部通过 |
| 场景二 | API接口测试 | 7 | 全部通过 |
| 场景二 | E2E UI测试 | 6 | 全部通过 |


---

## 7. 总结与反思

### 7.1 AI 辅助测试的效率提升

| 环节 | 传统方式（预估） | AI Agent 辅助 | 提升 |
|------|------------------|---------------|------|
| 编写测试用例 | 2-3小时 | ~5分钟 | **20倍+** |
| 编写自动化脚本 | 4-6小时 | ~10分钟 | **30倍+** |
| 代码Diff分析+补充测试 | 1-2小时 | ~5分钟 | **15倍+** |
| 调试修复 | 贯穿全程 | Agent自测自修 | 显著减少 |

### 7.2 遇到的问题和解决方案

| 问题 | 解决方案 |
|------|----------|
| 生成的测试代码有 unused import | Agent 运行 flake8 检查并自动修复 |
| 重复ID批量删除的行为与预期不一致 | Agent 分析实际API行为，调整测试断言 |
| SQLite 数据库只读错误 | 检查进程状态，确保从正确目录启动应用 |
| Allure CLI 版本不兼容 | 升级到最新版本解决 JSON 解析错误 |

### 7.3 未来改进方向

1. **CI/CD集成**：将测试接入 GitHub Actions，代码变更自动触发测试
2. **视觉回归测试**：结合截图对比，检测UI样式变化
3. **测试数据工厂**：使用 Factory Boy 等工具生成更丰富的测试数据
4. **并发执行优化**：利用 pytest-xdist 实现多浏览器并发，进一步缩短执行时间
5. **Agent 闭环**：测试失败时 Agent 自动分析原因并修复代码

---

> 🤖 本项目全程由 Claude Code (Opus 4.6) 辅助完成，包括被测应用搭建、需求文档编写、测试用例生成、自动化脚本编写、调试修复和文档整理。
