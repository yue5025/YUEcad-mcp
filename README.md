# CAD-MCP v3.0 — 项目源码框架

> 交付日期: 2026-07-23
> 版本: v3.0.0
> 作者: 姚军岳 (yue5025)

## 目录结构

```
cad-mcp/
├── src/
│   ├── __init__.py           # 包初始化 (v3.0.0)
│   ├── cad_backend.py        # 抽象基类 (23 个方法接口)
│   ├── cad_controller.py     # COM 后端 (AutoCAD/浩辰/中望)
│   ├── ezdxf_backend.py      # 纯 Python 无头后端
│   ├── skill_registry.py     # 技能注册中心 (8 个技能包)
│   ├── server.py             # MCP 服务器 (20 个工具)
│   ├── nlp_processor.py      # 自然语言命令解析器
│   ├── cad_verifier.py       # 结构施工图合规校验
│   └── config.json           # 运行配置
├── .gitignore
├── requirements.txt
└── README.md
```

## 接口概要

所有绘图操作通过 `CADBackend` 抽象基类统一调用，当前预留 23 个接口：

**生命周期**: start / is_running / close / save / refresh_view
**图层**: create_layer
**绘图**: draw_line / draw_circle / draw_arc / draw_ellipse / draw_polyline / draw_rectangle / draw_text / draw_hatch
**标注**: add_dimension
**读操作**: list_all_entities / get_entity_info / find_at_point / capture_state
**验证链**: preview_operation / verify_execution
**高级**: execute_lisp / capture_viewport

## 技能包 (8 个)

| 技能 | 功能 |
|------|------|
| init_layers | 10 层标准施工图图层 |
| bearing_platform | 矩形承台轮廓 |
| circular_pile | 圆桩断面 |
| pile_longitudinal_rebar | 桩纵筋 (24边形+SOLID) |
| spiral_hoop | 螺旋箍筋 |
| platform_rebar | 承台双向钢筋 |
| dimension_rect | 四边线性标注 |
| pile_layout | 桩位平面布置 |

## 安装

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
```

## 版本

- v1.0: 基础 COM 后端
- v2.0: + 预览验证 + NLP
- v3.0: + 双后端 + 技能系统 + Plan/Act
- v4.0: 规划中 (可行性验证阶段)
