# Reddit 手动发布包 / Copy-Paste Kit

> 用法：选一个版 → 复制标题 → 复制正文 → 发布 → 立刻在自己帖子下发第一条评论。
> 全程约 3 分钟。**不要改措辞去"加强语气"**，下面每一句都是按 Reddit 的阅读习惯调过的。

---

## 发帖前 30 秒必做

1. **把编辑器切到 Markdown 模式**（编辑框下方有 `Switch to Markdown Editor` / 图标）。Fancy Pants 编辑器会把 `**粗体**` 原样显示成星号。
2. **看这个版要不要选 Flair**。r/singularity 必须选，不选会被 automod 直接移除。
3. **确认标题没有全大写、没有感叹号、没有 emoji。**

---

# 版本 A：r/LocalLLaMA

> 这个版的人天天在骂闭源、研究怎么本地跑模型。重点讲 **18 个月强制开源 + 本地匿名无后门**，别提"解除审查"，提"价值层/能力层"他们才认。

## 标题（复制这一行）

```
A draft accord for AI governance: 18-month staged open-source for frontier weights
```

## 正文（复制到正文框）

```markdown
I've been frustrated by how AI governance discussions go: either "regulate
everything" or "open everything," and neither survives contact with an actual
legislative process, because neither specifies **a trigger, an auditor, or a
cost model**.

So I tried to write one that does. Three mechanisms.

**1. Staged release.** Frontier weights enter the public domain 18 months after
first commercial inference, or at N+2 generations. The interesting part was
closing the arbitrage: "research preview" can delay the commercial clock
forever, and minor finetunes can fake generational progress. So there are three
triggers, including a 30-month backstop from training completion, and "new
generation" requires either ≥3x training compute or ≥20% relative capability
gain on public benchmarks.

**2. Two-layer guardrails.** This is where I had to abandon my own first draft.
I originally wrote "lift all guardrails for verified adults" — then realized a
verified adult can also ask for synthesis pathways. So the draft splits:
value-layer filtering (sex, politics, offense, art) lifted for verified adults;
capability-layer constraints (CBRN, autonomous exploit weaponization) never
lifted. One is a value judgment. The other is an operational capacity for
irreversible physical harm.

**3. Crime economics.** Becker's model assumes the offender pays the cost. In
cybersecurity they don't — botnet compute is paid for by infected victims. So
"raise attack cost" does nothing to the attacker's margin. The fix isn't more
defense, it's internalizing the externality: IoT security baselines,
supply-chain liability, statutory update obligations.

Two things I had to concede, and I'd rather say them up front than have them
pointed out: **unlearning is not a security boundary** (few-shot finetuning
restores erased capability — I had to move the whole CBRN defense from the
knowledge layer to physical pathway control), and **latency asymmetry can't stop
zero-days** (it's an enhancement, not a foundation; the foundation is attack
surface reduction and memory safety).

Full bilingual text, plus a 10-question FAQ that answers the strongest
objections against it: https://github.com/zhang-san-dev-sketch/ai-accord

I'm posting this to get it taken apart, not to get agreement. If the export
control conflict kills Pillar I entirely, I want to know.
```

---

# 版本 B：r/singularity

> 这个版偏宏观制度推演。重点讲 **"把宣言写成法条"** 这个方法论差异，以及犯罪经济学那一段——他们吃这个。

## 标题（复制这一行）

```
I tried to write AI governance as a statute instead of a manifesto — with triggers, auditors, and a cost model
```

## 正文（复制到正文框）

```markdown
Most AI governance writing fails the same test: it says what *should* happen,
not **when it triggers, who checks, or who pays**. A manifesto can say "AI
should be safe." A statute has to answer all three.

I tried to draft the statute. Three mechanisms, each with its own failure mode
documented.

**Pillar I — Time-bound compulsory licensing.** Frontier weights become public
18 months after first commercial inference, or at N+2 generations. Giants keep
an exclusivity window to recoup R&D, then sell generational defense advantage
instead of permanent monopoly. Three triggers close the arbitrage routes
("research preview" delaying the clock, finetunes faking generational progress).

**Pillar II — Accountability-matched access.** Not "no guardrails," which is the
caricature. The draft separates value-layer filtering (lifted for verified
adults — sex, politics, offense, art are value judgments with no objectively
correct answer) from capability-layer constraints (never lifted — CBRN
synthesis, autonomous exploit weaponization are operational capacities for
irreversible harm). Verification buys you the freedom to think, not the license
to build. Privacy is enforced by threshold secret sharing, not by policy
promises: session keys split across platform, independent auditor, and judiciary,
so the platform *cannot* decrypt alone. That's math, not a pinky promise.

**Pillar III — Asymmetric civilian defense.** This is the part I'm least sure
about. The appealing version is "edge small models get millisecond threat
warnings over a fast lane." But that argument has an unstated premise: that
attackers are excluded from the fast lane. If the fast lane is open, attackers
share the latency advantage. So the honest version is traffic-shape
classification (high fan-out, low-entropy payloads, scanning distributions) with
QoS degradation — no identity screening, anonymity preserved, but it can't stop
zero-days.

And the economics point I think is most underrated: **Becker's model assumes the
offender bears the cost.** In cybersecurity they don't. Botnet compute is paid
for by infected victims, so the attacker's marginal cost approaches zero and
"raising attack cost" inflicts no pain on the actual attacker. The fix is to
internalize the externality — security baselines, supply-chain liability,
statutory update obligations — so that insecurity lands on the manufacturer's
balance sheet rather than the victim's.

Full text (bilingual, with a 10-question FAQ and a glossary): https://github.com/zhang-san-dev-sketch/ai-accord

Where does this break first? My own guess is the export-control conflict in
Pillar I.
```

---

# 发完立刻发这条评论（两个版通用）

> 这是关键一步。Reddit 上"作者在场"会显著影响帖子存活率和讨论质量。

```markdown
Author here. Two things I'd rather flag myself than have flagged for me:

1. **Unlearning doesn't work** against anyone with compute. My first draft had
   "unlearn CBRN knowledge before open-sourcing" as the safety measure. Then I
   read enough capability-recovery papers to realize that's theater. The draft
   now moves the defense to physical pathway control (precursor registration,
   synthesis-order screening, export control) and explicitly admits open release
   shifts responsibility to national regimes. That's a real cost, and I'd rather
   state it than hide it.

2. **The two-layer guardrail split is the load-bearing wall.** If someone can
   show that value-layer and capability-layer can't actually be separated at the
   model level, Pillar II collapses. I suspect this is the weakest joint.

What I'm least confident about: whether Pillar I survives export control at all,
and whether the threshold secret sharing scheme is practically deployable at
consumer scale. Happy to be told I'm wrong on either.
```

---

# 如果帖子被删，看提示对症下药

| 你看到的 | 真实原因 | 怎么办 |
|---|---|---|
| 帖子发出但**只有自己可见**、零浏览 | automod 静默移除（karma 不足或账号太新） | 换小版先攒 karma，或等 7 天 |
| 提示 **"Your post was removed"** + flair 相关 | 没选 Flair | 编辑帖子选上 flair，或重发时选 |
| 提示 **"Looks like you're new here"** | 账号年龄限制 | 只能等，或联系 mod |
| 提示 **self-promotion / 10% rule** | 你近期发的全是自己的链接 | 先去别人帖下认真评论几条 |
| 完全没反应（几分钟后仍 0 浏览） | 进了 spam 队列 | 别重发，等 24 小时；重发会被判 spam |

**最重要的一条**：如果被静默移除，**不要立刻重发**。同一内容短时间内重发，会从"新号"升级为"spam 号"。

---

# 发布顺序建议

| 顺序 | 版 | 理由 |
|---|---|---|
| 1 | r/LocalLLaMA | 受众最对口，对"18 个月开源"最有共鸣 |
| 2 | 等 2 小时 | 看第一帖反馈，有硬伤先改 README 再发第二贴 |
| 3 | r/singularity | 受众更宏观，适合放修订后的版本 |

**别同时发。** 同一账号 20 分钟内跨版发同样内容，是最典型的 spam 特征。
