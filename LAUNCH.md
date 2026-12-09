# 发布与传播方案 / Launch Kit

> 给这份公约配一套能真正带来读者的分发材料。
> 原则：**不刷量、不买流量、不搞水军。** 一份思想文本靠的是被对的人看见，不是被多的人看见。

---

## 一、定位一句话（所有渠道的地基）

**中文**：这是一份把"AI 该被谁管、怎么管"写成可立法条文的宣言——不是控诉，是设计图。

**英文**：A manifesto that reads like a statute: not a complaint about AI governance, but a blueprint with triggers, audits, and economics.

**关键差异点**（传播时必须反复强调，这是它区别于其他 AI 宣言的地方）：

> 别的宣言在喊"要安全"或"要自由"。这份宣言给出了**可执行的触发器**：18 个月怎么算、代际怎么认定、私密怎么用密码学保证、防御怎么用经济学算账。

---

## 二、首发渠道与优先级

| 顺序 | 渠道 | 为什么 | 注意 |
|---|---|---|---|
| 1 | **Hacker News**（Show HN） | 单篇能带来最大高质量流量，读者正好是目标人群 | 标题必须低调、技术化，禁止营销腔；周中上午发（美东 8–10 点） |
| 2 | **Reddit** r/singularity、r/artificial、r/cybersecurity | 三个子版对应你三大支柱 | 先读版规；r/MachineLearning 大概率删，别浪费时间 |
| 3 | **X / Twitter** 长推串 | 金句适合截图传播 | 用 README 里的「可引用金句」区 |
| 4 | **V2EX**「分享创造」节点 | 中文技术圈，反馈质量高 | 标题写清楚"我写了份 AI 治理公约"，别装 |
| 5 | **知乎** | 长文友好，适合放全文 | 问题下回答比单独发文章流量大 |
| 6 | **即刻** | 短平快，适合金句卡片 | 配图很重要 |
| 7 | **少数派 / 机核** | 如果愿意写导读长文 | 需要额外改写，不能直接贴 |

---

## 三、各渠道文案（可直接复制）

### 1. Hacker News — Show HN

**标题**（选一个，别改得太花）：

```
Show HN: A draft accord for AI governance – triggers, audits, and economics
```

```
Show HN: Staged open-source mandate for frontier models (draft, seeking critique)
```

**首楼自评**（必须自己先发一条，解释动机，否则会被当成推广）：

```
Author here. I kept seeing AI governance proposals that were either
"regulate everything" or "open everything," and neither survives contact
with an actual legislative process, because neither specifies a trigger,
an auditor, or a cost model.

So I tried to write one that does. Three mechanisms:

1. Staged release: frontier weights become public 18 months after first
   commercial inference, or after N+2 generations. The hard part was
   closing the arbitrage – "research preview" can delay the clock forever,
   and minor finetunes can fake generational progress. So there are
   three triggers, including a 30-month backstop from training completion.

2. Two-layer guardrails. This is the part I expect to get hammered on.
   The draft separates *value-layer* filtering (sex, politics, offense,
   art – lifted for verified adults) from *capability-layer* constraints
   (CBRN synthesis, autonomous exploit weaponization – never lifted).
   Without that split, "adult autonomy" and "don't build bioweapons"
   are in direct contradiction.

3. Crime economics. Becker's model assumes the offender pays the cost.
   In cybersecurity they don't – botnet compute is paid for by infected
   victims. So "raise attack cost" does nothing to the attacker. The
   fix is internalizing the externality: IoT baselines, supply-chain
   liability, statutory update obligations.

I also had to concede two things I didn't want to: unlearning is not a
security boundary (few-shot finetuning restores erased capability), and
latency asymmetry can't stop zero-days.

Full text + FAQ (10 objections, answered honestly) in the repo.
Genuinely want the holes punched in this. Especially: who audits the
auditors, and does the export-control conflict kill Pillar I entirely?
```

---

### 2. X / Twitter 长推串

**第 1 条（钩子）**

```
我写了一部"AI 治理法"草案，不是宣言。

区别在于：宣言可以说"应该更安全"，法律必须回答——
什么时候触发？谁来审计？成本由谁承担？

这份文件回答了这三件事。🧵
```

**第 2 条**

```
支柱一：模型权重不是永久私产，是有期限的租约。

商用满 18 个月，或落后两代，必须公开。

但"商用"和"代际"都能被套利——无限延长"研究预览"，或用微调版刷代际。
所以设了三重触发器，含 30 个月兜底。
```

**第 3 条（最容易被转的一条）**

```
我原来写"向实名成人解除一切护栏"。

后来发现这和"防止生化武器合成"直接冲突——
一个实名的人，同样可以索要合成路径。

修法是把护栏拆成两层：

价值层（性/政治/冒犯/艺术）→ 解除
能力层（CBRN/武器化/基础设施攻击）→ 不解除

实名换的是"怎么想"的自由，不是"怎么造"的许可。
```

**第 4 条**

```
支柱三最难写。

"端侧小 AI 靠速度差防御"听着很爽，但有个隐藏前提：
攻击者得被排除在快车道外。

如果快速通道开放，攻击者也在上面；如果封闭，就要身份审查，
那就和"匿名自由"打架了。

诚实版本：速度差来自流量形态识别，不来自身份。
```

**第 5 条**

```
最后一条，也是最反直觉的：

贝克尔犯罪经济学假设罪犯承担成本。
但僵尸网络的算力，是被感染的受害者设备在付。

攻击者边际成本≈0，所以"提高攻击成本"对他毫无痛感。

真正的修法不是加防御，是让不安全变成厂商的账单。
```

**第 6 条（收尾）**

```
全文开源，含 10 条 FAQ，每条都是我自己最怕被问到的问题。

我不确定这些设计对不对，但确定"不提触发器"的宣言没有立法价值。

仓库在这，欢迎来拆：
[链接]
```

---

### 3. Reddit（r/singularity）

**标题**

```
I tried to write AI governance as a statute instead of a manifesto — with triggers, auditors, and a cost model. Roast it.
```

**正文**

```
Most AI governance writing fails the same test: it says what should
happen, not when it triggers, who checks, or who pays.

I drafted one that tries to answer all three. Summary:

- **Staged release**: weights go public 18 months after first commercial
  inference (or N+2 generations). Three triggers to close the "research
  preview" and "finetune = new generation" loopholes.
- **Two-layer guardrails**: value-layer filtering lifted for verified
  adults; capability-layer (CBRN, autonomous exploit weaponization)
  never lifted. Without this split the proposal contradicts itself.
- **Asymmetric civilian defense**: common-carrier AI backbone, edge
  small models, and — the part I think is most underrated — internalizing
  the attack cost externality via IoT baselines and supply-chain liability.

Two concessions I make in the text: unlearning doesn't work against
actors with compute, and latency advantage doesn't stop zero-days.

Full text (bilingual, with a 10-question FAQ that answers the strongest
objections against it): [link]

I'm specifically interested in where Pillar I breaks under export control.
```

---

### 4. V2EX「分享创造」

**标题**

```
我写了份 AI 治理公约草案，试着把"应该管"写成"怎么管"
```

**正文**

```
看了太多 AI 宣言，共同问题是只表态、不设计。

所以试着写了一版能落地的：三重触发器、门限解密、公共承运人、
犯罪经济学修正。中英双语，带 10 条 FAQ（都是我自己最怕被问的）。

几个我改了很多遍的地方：

1. 原来写"实名成人解除一切护栏"，发现和防生化武器冲突，只能拆成
   价值层/能力层。
2. 原来写"对 CBRN 做 unlearning"，查了论文发现消融可被少量微调恢复，
   等于自欺欺人。改成物理路径管控。
3. 原来写"脱敏哈希 + 司法解密"，密码学上不成立（哈希不可逆，没法取证）。
   改成门限密钥分片 + 透明日志。

仓库：[链接]

欢迎从法学/密码学/安全角度拆。找漏洞比点赞有价值。
```

---

### 5. 知乎

**问题选择**（找已有高关注问题去回答，比发文章流量大 3–5 倍）：

- 「如何看待 AI 对齐与 AI 安全？」
- 「开源大模型会不会带来安全风险？」
- 「AI 监管应该怎么做？」

**开头**（知乎必须前两句就立住）：

```
先说结论：绝大多数 AI 治理讨论之所以无法落地，不是立场错了，
而是缺少三个东西——触发器、审计者、成本承担方。

我试着写了一份把这三样都填上的草案。下面是要点，全文在 GitHub。
```

---

### 6. 即刻 / 朋友圈（金句卡片）

直接拿 README 的「可引用金句」做图，每条一张。配文：

```
写了一份 AI 治理公约。

最受欢迎的一句是："实名换的是'怎么想'的自由，不是'怎么造'的许可。"

全文开源，欢迎来拆。
```

---

## 四、发布节奏（72 小时）

| 时间 | 动作 | 目的 |
|---|---|---|
| D0 上午（美东） | HN + X 长推串 | 抢第一波高质量流量 |
| D0 下午 | Reddit 三个子版（间隔 2 小时，别同时发） | 覆盖不同社区 |
| D1 | V2EX + 知乎回答 | 中文技术圈沉淀 |
| D1 晚 | 即刻金句卡片 | 轻量扩散 |
| D2 | 根据评论修订 README，commit 记录改动 | **这是最有说服力的动作**：让人看到文本在进化 |

**D2 的修订比任何宣传都有效。** 一个"被批评后真的改了"的仓库，可信度远高于一个完美的仓库。

---

## 五、几个必须避免的坑

1. **别在标题里用"颠覆""震撼""必读"**——技术社区对此免疫，且会直接判定为营销号。
2. **别同时发多个社区**——同一账号短时间跨版发同样内容，会被判定为 spam。
3. **别删批评**——Issue 里的尖锐批评是最好的背书。回复它，别关它。
4. **别承诺你做不到的事**——比如"这将改变监管"。让文本自己说话。
5. **准备好被真正懂行的人打脸**——特别是密码学部分（门限解密的具体参数）和安全部分（unlearning 的文献）。被打脸后改，比硬撑强。

---

## 六、如果只想做一件事

**发 HN，然后老老实实回复每一条评论。**

一份有争议但作者认真回应的帖子，比十篇无人回应的转载更有价值。HN 的评论区本身就是最好的同行评审。

---

## 七、关于「给 awesome 列表提 PR 收录」——先别急

这是流传最广的引流建议，但**对刚发布的个人宣言，成功率接近于零**。我把最对口的两个列表实际查了一遍：

| 列表 | 星标 | 实际收录什么 | 我们能进吗 |
|---|---|---|---|
| `EthicalML/awesome-artificial-intelligence-regulation` | 1.5k | 按国家分类的**官方监管文件**（EU AI Act、美国 EO 等） | ❌ 不收个人提案 |
| `agentrust-io/awesome-ai-governance` | 80 | 工程向资源：policy-as-code 工具、guardrail 框架、标准规范 | ❌ 偏软件与标准，不收宣言 |
| `AthenaCore/AwesomeResponsibleAI` | 158 | 论文、报告、课程 | ⚠️ 可能，但需包装成 research proposal |

**结论：不要现在提。** 现在提 PR 有三个坏处：
1. 被拒之后，这些列表的维护者会记住你的仓库是"自我推广"；
2. 大多数 awesome 列表的 CONTRIBUTING 明确排除 opinion piece 与 self-submission；
3. 浪费时间，而这段时间本该用来回复 HN/Reddit 的真实评论。

**正确的时机**：等仓库有 50+ star、或被 HN/Reddit 讨论过、或被别人引用之后。那时提 PR 叫"收录一个有影响力的资源"，现在提叫"给自己打广告"。

---

### 附：等时机成熟后再用的 PR 申请语

**PR 标题**
```
Add: The AI Accord — staged open-source mandate & accountability-matched access
```

**PR 正文**（简短，别写小作文）
```
This PR adds a governance framework proposal to the [对应分类] section.

**What it is:** A bilingual (EN/CN) institutional design for frontier AI
governance, structured as three mechanisms rather than principles:

1. Time-bound compulsory licensing — weights enter the public domain 18
   months after first commercial inference, or at N+2 generations, with
   three anti-arbitrage triggers (including a 30-month backstop).
2. Accountability-matched access — a two-layer guardrail model that
   separates value-layer filtering (lifted for verified adults) from
   capability-layer constraints (CBRN, autonomous exploit weaponization,
   never lifted).
3. Asymmetric civilian defense — common-carrier routing, edge-model
   threat intelligence with multi-signature provenance, and
   internalization of attack-cost externalities via supply-chain liability.

**Why it may be relevant here:** It is one of the few proposals that
specifies triggers, auditors, and cost allocation rather than restating
values, and it explicitly documents its own failure modes (unlearning is
not a security boundary; latency asymmetry cannot stop zero-days).

**Link:** https://github.com/zhang-san-dev-sketch/ai-accord
**License:** CC BY-SA 4.0

Happy to adjust placement or trim the description to match the list's style.
```

**关键**：一句话说清"为什么适合这个列表"，别复述全文。维护者每天看几十个 PR，读不完你的宣言。

---

## 八、传播失真比没人看更严重

有一条底线必须写在方案里：**发帖文案不能比原文更刺激。**

为了让帖子"有流量"，很容易把文件里最难、最反直觉的设计删掉，只留下最抓眼的部分。比如把「价值层解除 / 能力层保留」这套两层结构，简化成「verified adults get zero censorship」——这在 r/LocalLLaMA 会收获掌声，在 r/singularity 或 r/aiethics 会被当成立场极端的帖子群嘲。

更糟的是：**点进来的人会发现原文和你宣传的不一样。** 一次失真传播换来的流量，会在第二次失去全部可信度。

所以 Reddit/HN 的帖子必须包含这句（几乎不能省）：

> To be clear: value-layer censorship is lifted for verified adults, but
> capability-layer constraints (CBRN synthesis, autonomous exploit
> weaponization) are **not** lifted. One is a value judgment; the other is
> an operational capacity for irreversible physical harm.

这句话会让帖子少一些"无脑点赞"，但换来的是**能认真讨论的读者**——而后者才会给你提 Issue、帮你传播、替你背书。
