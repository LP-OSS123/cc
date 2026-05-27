# 家庭菜单小程序

家庭内部使用的小程序，用于浏览菜品、点菜、生成采购清单。

## 快速开始（日常使用）

电脑开机后，双击 `start_all.bat`，会弹出两个窗口：

| 窗口 | 用途 |
|------|------|
| 家庭菜单-后端 | Python 后端服务 |
| 家庭菜单-穿透 | ngrok 公网穿透 |

两个窗口开着别关即可，手机端就能正常访问。

如果隧道断了但后端还活着，单独双击 `auto_tunnel.bat`。

---

## 技术栈

| 层 | 技术 |
|----|------|
| 小程序前端 | 微信原生（WXML + WXSS + JS） |
| 后端 API | Python FastAPI + SQLite |
| 公网穿透 | ngrok（免费固定域名） |

## 项目结构

```
family-menu/
├── miniprogram/        # 微信小程序前端
│   ├── app.js/app.json/app.wxss
│   ├── pages/
│   │   ├── index/      # 菜单浏览
│   │   ├── detail/     # 菜品详情
│   │   ├── cart/       # 点菜清单
│   │   └── admin/      # 厨师管理
│   └── utils/api.js    # API 封装
├── backend/            # FastAPI 后端
│   ├── main.py         # API 入口
│   ├── database.py     # SQLite 连接
│   ├── models.py       # 数据模型
│   ├── seed_data.py    # 预装 90 道菜谱
│   └── static/images/  # 菜品图片
├── start_all.bat       # 一键启动（后端 + 穿透）
└── auto_tunnel.bat     # 穿透自动重连
```

## 开发者部署

### 前置条件

- Python 3.11+，安装依赖：`pip install fastapi uvicorn`
- 微信开发者工具：[下载](https://developers.weixin.qq.com/miniprogram/dev/devtools/download.html)
- ngrok：[下载](https://ngrok.com/download)，注册免费账号绑定 authtoken

### 本地开发

```bash
cd backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

微信开发者工具导入 `miniprogram` 目录，AppID 填入你的小程序 AppID。开发者工具中勾选「不校验合法域名」。

### 上线给家人用

1. 注册 ngrok 免费账号，配置 authtoken
2. 启动 ngrok：`ngrok http 8000`，获取固定域名
3. 将域名填入 `miniprogram/app.js` 的 `apiBase`
4. 在微信小程序后台「服务器域名」中添加该域名（request + downloadFile）
5. 微信开发者工具中上传代码
6. 微信后台「版本管理」→ 设为体验版
7. 「成员管理」→ 添加体验成员

### 修改厨师密码

```bash
$env:CHEF_PASSWORD = "你的新密码"
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

默认密码：`123456`

---

## 常见问题

| 问题 | 原因 | 解决 |
|------|------|------|
| 手机端请求失败 | 隧道断了 | 双击 `auto_tunnel.bat` |
| 管理页密码是什么 | — | 默认 `123456` |
| 图片显示不出来 | 隧道带宽慢 | 图片已压缩至 ~30KB/张 |
| 手机扫体验码打不开 | 体验码过期 | 在微信下拉列表/搜索小程序名称打开 |
