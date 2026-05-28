# DivinePath - 占卜应用详细规划文档

## 📋 项目概述

**DivinePath** 是一款结合水晶凝视、灵乩板和塔罗牌的每日占卜应用，为用户提供每日运势解读，并通过内购系统实现变现。

---

## 🏗️ 技术架构

### 前端 (React)
- **框架**: React 18+ with TypeScript
- **移动端**: React Native (iOS & Android)
- **状态管理**: Zustand 或 Redux Toolkit
- **UI库**: NativeWind (Tailwind for React Native) + Reanimated 2 (动画)
- **导航**: React Navigation 6+
- **本地存储**: AsyncStorage + WatermelonDB (离线数据)
- **动画效果**: Lottie (水晶/灵乩板动画), Skia (自定义绘图)

### 后端 (Python)
- **框架**: FastAPI (高性能, 异步支持)
- **数据库**: PostgreSQL (主数据库) + Redis (缓存/会话)
- **ORM**: SQLAlchemy + Alembic (迁移)
- **认证**: JWT + OAuth2 (Google/Apple登录)
- **任务队列**: Celery + Redis (定时任务, 邮件通知)
- **支付集成**: Stripe API + RevenueCat (应用内购买管理)
- **部署**: Docker + Kubernetes / AWS ECS

### 基础设施
- **云服务**: AWS (EC2, RDS, S3, CloudFront)
- **监控**: Sentry (错误追踪), Prometheus + Grafana (性能监控)
- **CI/CD**: GitHub Actions
- **版本控制**: Git + GitHub

---

## 🎯 核心功能模块

### 1. 用户系统
- **注册/登录**: 邮箱、Google、Apple ID
- **用户档案**: 头像、昵称、星座、生日
- **订阅状态**: 免费用户 vs 高级会员
- **抽取历史**: 查看过往占卜记录

### 2. 每日占卜系统
#### 2.1 三种占卜模式
- **🔮 水晶凝视 (Crystal Gazing)**
  - 视觉: 3D水晶球动画，雾气效果
  - 交互: 长按水晶球，雾气逐渐散去显示图像/文字
  - 解读: 基于颜色、形状、象征物的组合解读
  
- **🪞 灵乩板 (Planchette/Ouija)**
  - 视觉: 复古灵乩板界面，指针自动移动
  - 交互: 用户心中默念问题，指针自动指向字母/数字
  - 解读: 拼凑出的单词/短语 + 上下文解释
  
- **🃏 塔罗牌 (Tarot)**
  - 视觉: 精美塔罗牌组，洗牌动画
  - 交互: 虚拟抽牌 (单张/三张牌阵)
  - 解读: 正位/逆位含义 + 当日运势关联

#### 2.2 抽取逻辑
```python
# 伪代码示例
def daily_divination(user_id, method='tarot'):
    # 检查今日是否已抽取
    if has_drawn_today(user_id):
        return {"error": "Already drawn today"}
    
    # 根据用户属性生成种子 (星座、生日等增加个性化)
    seed = generate_personalized_seed(user_id, date.today())
    
    # 随机抽取 (可复现)
    random.seed(seed)
    
    if method == 'crystal':
        result = draw_crystal_vision()
    elif method == 'planchette':
        result = draw_planchette_message()
    elif method == 'tarot':
        result = draw_tarot_spread()
    
    # 保存结果
    save_divination_result(user_id, result)
    
    # 扣除免费次数或付费次数
    decrement_free_or_paid_draws(user_id)
    
    return result
```

### 3. 变现系统
#### 3.1 免费额度
- 每日 **1次** 免费抽取 (任选一种方式)
- 新用户赠送 **3次** 额外抽取

#### 3.2 付费选项
| 商品 | 价格 | 内容 |
|------|------|------|
| 额外抽取 x3 | $0.99 | 3次任意抽取 |
| 额外抽取 x10 | $2.99 | 10次任意抽取 |
| 周卡 | $4.99 | 7天无限抽取 + 详细解读 |
| 月卡 | $9.99 | 30天无限抽取 + 详细解读 + 专属提示 |
| 年卡 | $59.99 | 365天无限抽取 + 所有高级功能 |

#### 3.3 提示系统 (Hints)
- **基础提示**: 免费 (简短关键词)
- **深度解读**: 付费解锁 ($0.49/次 或 会员免费)
  - 详细分析 (300-500字)
  - 行动建议
  - 相关幸运色/数字/时间
- **追问功能**: 针对结果提出一个具体问题 ($0.29/次)

#### 3.4 支付流程
```
用户点击购买 → 
选择商品 → 
调用 RevenueCat SDK → 
Apple/Google 支付确认 → 
Webhook 通知后端 → 
更新用户余额/订阅状态 → 
前端实时更新 UI
```

### 4. 内容系统
#### 4.1 解读数据库
- **塔罗牌**: 78张牌 × 正位/逆位 × 100+ 情境标签 = 15,600+ 条解读
- **水晶意象**: 50种颜色 × 30种形状 × 20种象征 = 30,000+ 组合
- **灵乩信息**: 预生成 500+ 短语模板 + 动态组合逻辑

#### 4.2 AI增强 (可选进阶功能)
- 使用 LLM (如 GPT-4) 生成个性化解读
- 根据用户历史抽取记录提供连贯性分析
- 情感分析调整解读语气

---

## 📁 项目目录结构

```
divinepath/
├── frontend/                  # React Native 前端
│   ├── src/
│   │   ├── components/       # 可复用组件
│   │   │   ├── CrystalBall/
│   │   │   ├── PlanchetteBoard/
│   │   │   ├── TarotCards/
│   │   │   └── common/
│   │   ├── screens/          # 页面
│   │   │   ├── HomeScreen.tsx
│   │   │   ├── DivinationScreen.tsx
│   │   │   ├── HistoryScreen.tsx
│   │   │   ├── ProfileScreen.tsx
│   │   │   └── StoreScreen.tsx
│   │   ├── navigation/       # 路由配置
│   │   ├── store/            # 状态管理
│   │   ├── services/         # API 调用
│   │   ├── hooks/            # 自定义 Hooks
│   │   ├── utils/            # 工具函数
│   │   ├── assets/           # 图片、动画、字体
│   │   └── types/            # TypeScript 类型定义
│   ├── package.json
│   └── tsconfig.json
│
├── backend/                   # Python FastAPI 后端
│   ├── app/
│   │   ├── api/              # API 路由
│   │   │   ├── v1/
│   │   │   │   ├── auth.py
│   │   │   │   ├── divination.py
│   │   │   │   ├── payments.py
│   │   │   │   └── users.py
│   │   ├── core/             # 核心配置
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   └── celery_config.py
│   │   ├── db/               # 数据库相关
│   │   │   ├── base.py
│   │   │   ├── session.py
│   │   │   └── crud/
│   │   ├── models/           # SQLAlchemy 模型
│   │   │   ├── user.py
│   │   │   ├── divination.py
│   │   │   ├── transaction.py
│   │   │   └── subscription.py
│   │   ├── schemas/          # Pydantic 模式
│   │   ├── services/         # 业务逻辑
│   │   │   ├── divination_service.py
│   │   │   ├── payment_service.py
│   │   │   └── notification_service.py
│   │   ├── tasks/            # Celery 任务
│   │   │   ├── daily_reset.py
│   │   │   └── email_tasks.py
│   │   └── main.py           # 应用入口
│   ├── tests/                # 测试
│   ├── alembic/              # 数据库迁移
│   ├── requirements.txt
│   └── Dockerfile
│
├── shared/                    # 前后端共享的类型/常量
│   └── constants.json
│
├── docs/                      # 文档
│   ├── API.md
│   ├── DEPLOYMENT.md
│   └── CONTENT_GUIDE.md
│
├── docker-compose.yml
├── README.md
└── .github/
    └── workflows/
        ├── ci.yml
        └── deploy.yml
```

---

## 🗄️ 数据库设计

### 用户表 (users)
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255),
    google_id VARCHAR(255) UNIQUE,
    apple_id VARCHAR(255) UNIQUE,
    username VARCHAR(50) NOT NULL,
    avatar_url TEXT,
    zodiac_sign VARCHAR(20),
    birth_date DATE,
    timezone VARCHAR(50) DEFAULT 'UTC',
    free_draws_remaining INT DEFAULT 1,
    paid_draws_remaining INT DEFAULT 0,
    is_premium BOOLEAN DEFAULT FALSE,
    premium_expires_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
```

### 占卜记录表 (divinations)
```sql
CREATE TABLE divinations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    method VARCHAR(20) NOT NULL CHECK (method IN ('crystal', 'planchette', 'tarot')),
    result JSONB NOT NULL,  -- 存储具体结果 (牌面、图像、文字等)
    interpretation TEXT NOT NULL,
    hint_unlocked BOOLEAN DEFAULT FALSE,
    detailed_interpretation TEXT,
    lucky_color VARCHAR(20),
    lucky_number INT,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_divinations_user_date ON divinations(user_id, DATE(created_at));
```

### 交易记录表 (transactions)
```sql
CREATE TABLE transactions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    product_id VARCHAR(50) NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'USD',
    payment_provider VARCHAR(20) NOT NULL,  -- stripe, apple, google
    provider_transaction_id VARCHAR(255) UNIQUE,
    status VARCHAR(20) DEFAULT 'pending',  -- pending, completed, failed, refunded
    created_at TIMESTAMP DEFAULT NOW()
);
```

### 订阅表 (subscriptions)
```sql
CREATE TABLE subscriptions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    plan_type VARCHAR(20) NOT NULL,  -- weekly, monthly, yearly
    provider VARCHAR(20) NOT NULL,
    provider_subscription_id VARCHAR(255) UNIQUE,
    status VARCHAR(20) DEFAULT 'active',  -- active, cancelled, expired
    current_period_start TIMESTAMP,
    current_period_end TIMESTAMP,
    cancel_at_period_end BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
```

---

## 🔐 API 接口设计

### 认证相关
```
POST   /api/v1/auth/register          # 注册
POST   /api/v1/auth/login             # 登录
POST   /api/v1/auth/google            # Google 登录
POST   /api/v1/auth/apple             # Apple 登录
POST   /api/v1/auth/refresh           # 刷新 Token
POST   /api/v1/auth/logout            # 登出
```

### 占卜相关
```
GET    /api/v1/divination/daily-status      # 获取今日抽取状态
POST   /api/v1/divination/draw              # 执行抽取 (返回 AI 解读)
GET    /api/v1/divination/history           # 获取历史记录
GET    /api/v1/divination/{id}/hint         # 获取提示
POST   /api/v1/divination/{id}/unlock-detail # 解锁详细解读
GET    /api/v1/divination/knowledge/search  # 搜索知识库 (管理端)
POST   /api/v1/divination/knowledge/embed   # 生成知识条目向量 (管理端)
```

### 支付相关
```
GET    /api/v1/store/products               # 获取商品列表
POST   /api/v1/store/create-checkout        # 创建结账会话
POST   /api/v1/store/webhook/stripe         # Stripe Webhook
POST   /api/v1/store/webhook/revenuecat     # RevenueCat Webhook
GET    /api/v1/store/purchases              # 获取购买记录
```

### 用户相关
```
GET    /api/v1/users/me                     # 获取当前用户信息
PUT    /api/v1/users/me                     # 更新用户信息
GET    /api/v1/users/me/stats               # 获取统计数据
DELETE /api/v1/users/me                     # 删除账户
```

---

## 🎨 UI/UX 设计要点

### 视觉风格
- **主题色**: 深紫色 (#2D1B4E)、金色 (#D4AF37)、月光白 (#F5F5F5)
- **字体**: 神秘感衬线体 (标题) + 清晰无衬线体 (正文)
- **动效**: 
  - 水晶球: 粒子效果、光线折射
  - 灵乩板: 平滑指针移动、微震动反馈
  - 塔罗牌: 翻转动画、发光效果

### 关键页面流程
1. **启动页** → Logo 动画 + 占星背景
2. **引导页** (首次) → 选择偏好 (星座、感兴趣的主题)
3. **首页** → 今日运势概览 + 三种占卜方式入口 + 剩余次数显示
4. **占卜页** → 沉浸式互动体验 (全屏动画)
5. **结果页** → 解读文本 + 解锁提示按钮 + 分享功能
6. **商店页** → 商品卡片 + 用户评价 + 常见问题
7. **历史页** → 时间轴展示 + 筛选功能
8. **个人中心** → 订阅管理 + 设置 + 关于我们

### 交互细节
- **触觉反馈**: 抽取时震动、解锁成功时轻震
- **音效**: 水晶共鸣声、纸张翻动声、神秘背景音乐 (可关闭)
- **加载状态**: 占星符号旋转动画代替传统 loading
- **空状态**: 鼓励性文案 + 引导按钮

---

## 🚀 开发里程碑

### Phase 1: MVP (4-6 周)
- [ ] 基础项目搭建 (前后端框架)
- [ ] 用户注册/登录系统
- [ ] 单一占卜方式实现 (塔罗牌优先)
- [ ] 每日免费抽取逻辑
- [ ] 基础 UI 页面 (首页、占卜页、结果页)
- [ ] 本地数据存储
- [ ] 基础测试

### Phase 2: 变现功能 (3-4 周)
- [ ] 集成 RevenueCat / Stripe
- [ ] 付费抽取次数系统
- [ ] 提示解锁功能
- [ ] 订阅管理
- [ ] 支付 Webhook 处理
- [ ] 商店页面

### Phase 3: 内容丰富 (3-4 周)
- [ ] 水晶凝视模式
- [ ] 灵乩板模式
- [ ] 完整解读数据库填充
- [ ] 历史记录功能
- [ ] 分享功能 (社交媒体)

### Phase 4: 优化与发布 (2-3 周)
- [ ] 性能优化 (动画流畅度、加载速度)
- [ ] 多语言支持 (中英双语起步)
- [ ] 无障碍功能
- [ ] 应用商店素材准备
- [ ] Beta 测试
- [ ] 正式上线 (App Store + Google Play)

### Phase 5: 进阶功能 (持续迭代)
- [ ] AI 个性化解读
- [ ] 社区功能 (匿名分享)
- [ ] 推送通知 (每日提醒)
- [ ] 小部件 (Widget) 支持
- [ ] AR 水晶球体验
- [ ] 情侣/朋友合盘功能

---

## 🧪 测试策略

### 单元测试
- 后端: pytest (覆盖率目标 >80%)
- 前端: Jest + React Testing Library

### 集成测试
- API 测试: pytest + httpx
- E2E 测试: Detox (React Native)

### 手动测试清单
- [ ] 不同网络环境 (WiFi/4G/弱网)
- [ ] 不同设备尺寸 (手机/平板)
- [ ] 支付流程完整性
- [ ] 时区处理正确性
- [ ] 每日重置逻辑验证

---

## 📊 数据分析与监控

### 关键指标 (KPIs)
- DAU/MAU (日活/月活)
- 转化率 (免费→付费)
- ARPU (每用户平均收入)
- 留存率 (次日/7 日/30 日)
- 平均每次会话时长
- 最受欢迎的占卜方式

### 埋点事件
```javascript
// 示例事件
track('divination_draw_started', { method: 'tarot' })
track('divination_completed', { method: 'tarot', hint_unlocked: true })
track('purchase_initiated', { product_id: 'draws_x10' })
track('purchase_completed', { product_id: 'monthly_sub', amount: 9.99 })
track('share_triggered', { platform: 'instagram' })
```

### 监控工具
- **用户行为**: Mixpanel / Amplitude
- **崩溃报告**: Sentry
- **性能监控**: Firebase Performance
- **A/B 测试**: Optimizely / Firebase Remote Config

---

## ⚠️ 法律与合规

### 注意事项
1. **免责声明**: 明确标注"仅供娱乐，不构成专业建议"
2. **年龄限制**: 12+ (根据地区法规调整)
3. **隐私政策**: GDPR/CCPA 合规，明确数据收集范围
4. **支付条款**: 清晰说明退款政策
5. **内容审核**: 避免敏感/不当解读内容
6. **平台规范**: 遵守 Apple App Store 和 Google Play 关于"算命类"应用的规定

### 必要文档
- [ ] 隐私政策 (Privacy Policy)
- [ ] 服务条款 (Terms of Service)
- [ ] 订阅条款 (Subscription Terms)
- [ ] 退款政策 (Refund Policy)
- [ ] 社区准则 (如有社交功能)

---

## 💰 成本估算 (月度)

| 项目 | 预估成本 | 备注 |
|------|----------|------|
| 服务器 (AWS) | $50-200 | 初期用户量少时较低 |
| 数据库 (RDS) | $25-100 | PostgreSQL 实例 |
| CDN (CloudFront) | $10-50 | 静态资源加速 |
| 域名 + SSL | $20/年 | - |
| 开发者账号 | $99/年 (Apple) + $25一次性 (Google) | - |
| RevenueCat | 免费 (<$10k 月收入) | 超过后 1% 分成 |
| 短信/邮件服务 | $10-30 | SendGrid / Twilio |
| 监控工具 | $0-50 | Sentry 免费层够用 |
| **合计** | **$150-500/月** | 视用户规模而定 |

---

## 🎯 成功要素总结

1. **差异化体验**: 三种占卜方式的独特视觉效果和交互
2. **内容质量**: 深度、个性化、有共鸣的解读文案 (AI 增强 + 传统智慧)
3. **变现平衡**: 免费用户体验良好，付费价值明显
4. **用户留存**: 每日打卡机制、连续抽取奖励
5. **社交传播**: 易于分享的结果卡片、邀请奖励
6. **技术稳定**: 快速加载、流畅动画、低崩溃率
7. **合规运营**: 明确的娱乐定位、完善的法律文档
8. **AI 优势**: 每次解读都是独特的，避免重复感，提升用户惊喜度

### RAG 系统竞争优势
- **准确性**: 基于传统占卜文献，避免 AI 幻觉
- **个性化**: 结合用户星座、历史、情境生成专属解读
- **可扩展**: 知识库可持续扩充，支持多语言
- **成本可控**: 缓存 + 模型分级策略优化 LLM 调用成本

---

## 📝 下一步行动

1. **确认技术栈**: 是否有特定偏好需要调整？
2. **设计原型**: 是否需要先制作 Figma 原型？
3. **内容筹备**: 
   - 开始撰写塔罗/水晶/灵乩解读文案 (5000+ 条基础模板)
   - 收集传统占卜文献作为知识库来源
   - 设计 AI Prompt 模板确保解读风格一致
4. **启动开发**: 从哪个模块开始编码？
5. **团队组建**: 是否需要寻找设计师/内容创作者？
6. **AI 策略确认**: 
   - 选择 LLM 提供商 (OpenAI vs Claude vs 本地部署)
   - 确定 Embedding 模型 (OpenAI ada-002 vs 开源方案)
   - 制定知识库构建计划

---

*文档版本: v1.0*  
*最后更新: 2025*  
*作者: DivinePath 开发团队*
