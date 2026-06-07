# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Environment

- **OS**: Windows 11
- **Shell**: Git Bash (use Unix-style paths, e.g. `/d/CC/first`)
- **IDE**: VS Code

## Projects

### family-menu — 家庭菜单小程序（已完成，日常使用中）

家庭内部使用的菜品浏览/点菜小程序。

- **前端**: 微信原生小程序 (`family-menu/miniprogram/`)，4 个页面
- **后端**: Python FastAPI + SQLite，本地运行，通过 ngrok 公网穿透
- **启动**: 双击 `start_all.bat`（启动后端 8000 端口 + ngrok 隧道）
- **ngrok 固定域名**: `recharger-paralyze-posing.ngrok-free.dev`
- **数据库**: `backend/dish.db`（SQLite，无需安装）
- **厨师密码**: 环境变量 `CHEF_PASSWORD`，默认 `123456`
- **种子数据**: `backend/seed_data.py` 含约 90 道菜品，8 个分类，首次启动自动填充
- **图片**: `backend/static/images/`（43 张 JPG），后端也有动态 SVG 占位图端点
- **架构注意**: 购物车存 `wx.setStorageSync`（本地），不经过服务端；数据量小所以选 SQLite 而非 PostgreSQL

### weizhangben — 微账本（开发中，MVP 阶段，即将提审）

帮助微商/实体店主/团长管理订单和客户的轻量工具。免费版 50 条订单上限，专业版 9.9 元/月无限量。

- **前端**: 微信原生小程序 (`weizhangben/miniprogram/`)，9 个页面，5 个 TabBar
- **后端**: 微信云开发（云数据库 + 云函数，无自建服务器）
- **AppID**: `wxb5be76d9a1a01188`
- **云环境 ID**: `cloud1-d9g394m8l43f0dfda`
- **数据库集合**（权限：仅创建者可读写）:
  - `orders` — 订单记录，字段：productName/amount/customerName/status/createdAt 等
  - `customers` — 客户统计，新增订单时自动 upsert
  - `settings` — 用户套餐，字段：plan(free|pro)/maxOrders/orderCount/expiresAt
- **云函数**: `checkOrderLimit`、`getOpenid`、`adminUpgrade`、`adminReset`
- **付费**: 无应用内支付。用户联系客服微信 `13875945401` → 管理员长按「我的」页面版本号进入后台 → 输入密码 + 用户 openid + 天数开通
- **管理密码**: `liu112233.`（在 `cloudfunctions/adminUpgrade/index.js` 中）
- **审核开关**: `miniprogram/utils/config.js` 中 `REVIEW_MODE`，设为 `true` 时隐藏所有付费/升级入口，避免「虚拟支付」审核驳回
- **启动**: 微信开发者工具打开 `weizhangben/` 目录，编译即可（云函数需先部署）
- **TabBar**: 已有纯色占位图标（`miniprogram/images/tab-*.png`），后期可替换为正式图标
- **提审备忘**: 审核期间将 `REVIEW_MODE` 设为 `true`，提交前截图 5 张（首页必含），提供测试账号说明

### One-person company/ — 一人公司战略文档

- `2026年新手一人公司垂直SaaS落地可行性报告(1).docx` — 第三方可行性分析报告
- `微信生意人订单管理-产品设计文档.md` — weizhangben 产品需求文档
- `微信生意人订单管理-实施计划.md` — weizhangben 分步实施指南

## 通用约定

- 与用户使用简体中文沟通
- 微信小程序开发时优先使用微信云开发而非自建后端（省去服务器/域名/备案）
- 开发环境可用「不校验合法域名」选项跳过 HTTPS 校验
- `project.config.json` 中 `miniprogramRoot` 指向 `miniprogram/`，`cloudfunctionRoot` 指向 `cloudfunctions/`
