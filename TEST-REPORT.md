# 本地测试报告

以下为 0.1.0 的历史测试记录；1.0.0 的本地脚本检查结果见下方。

- 版本：0.1.0
- YAML 解析、名称约束、描述长度、metadata 类型及主文件行数检查：通过。
- 主文件引用路径检查：通过。
- Python 11 项单元/CLI/结构测试：全部通过。
- 脚本不能验证语义保持，须人工/AI复核。

```text
test_blank (__main__.TestStyle.test_blank) ... ok
test_cli (__main__.TestStyle.test_cli) ... ok
test_confirmed_and_unconfirmed (__main__.TestStyle.test_confirmed_and_unconfirmed) ... ok
test_disabled (__main__.TestStyle.test_disabled) ... ok
test_english_decimal (__main__.TestStyle.test_english_decimal) ... ok
test_invalid_bounds (__main__.TestStyle.test_invalid_bounds) ... ok
test_local_override (__main__.TestStyle.test_local_override) ... ok
test_main_references (__main__.TestStyle.test_main_references) ... ok
test_unknown_no_notice (__main__.TestStyle.test_unknown_no_notice) ... ok
test_zero_unknown (__main__.TestStyle.test_zero_unknown) ... ok
test_zh_lengths (__main__.TestStyle.test_zh_lengths) ... ok

                                                                      
----------------------------------------------------------------------
Ran 11 tests in 1.319s

OK

```

## 1.0.0 本地检查
- Python 单元、CLI 和引用结构测试：11 项通过（启用 UTF-8 模式）。
- 这些检查不证明模型行为或论文修改效果；新交互流程尚需在目标客户端实际验证。
