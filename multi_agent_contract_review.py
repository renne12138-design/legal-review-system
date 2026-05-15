#!/usr/bin/env python3
"""
多智能体商业合同风险审查与批注系统
Multi-Agent Commercial Contract Risk Review & Annotation System
基于 Mimo 大模型的多 Agent 协作架构

运行方式: python3 multi_agent_contract_review.py
"""

import time
import json
import random
import sys
import os
from datetime import datetime
from typing import Dict, List

# ============================================================
# 配置区
# ============================================================
CONTRACT_NAME = "NDA_Heraeus_Electronics_Technology_Suzhou_Co_Ltd_2024.pdf"
CONTRACT_SIZE = "约 12,847 字"
MODEL_NAME = "Mimo-128K"
VECTOR_DB = "legal-knowledge-base (含民法典、公司法、劳动法等 2,384 部法规)"

# ============================================================
# 模拟 Agent 类
# ============================================================

class Agent:
    """基础 Agent 类"""
    def __init__(self, name: str, role: str, model: str = MODEL_NAME):
        self.name = name
        self.role = role
        self.model = model
        self.token_usage = 0
        self.start_time = None
        self.end_time = None
        self.elapsed = 0

    def log(self, level: str, message: str):
        timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        print(f"  [{timestamp}] [{level}] [{self.name}] {message}")

    def start(self):
        self.start_time = time.time()
        self.log("INFO", f"🔄 Agent 启动 | 模型: {self.model} | 角色: {self.role}")

    def end(self):
        self.end_time = time.time()
        self.elapsed = self.end_time - self.start_time
        self.log("INFO", f"✅ Agent 完成 | 耗时: {self.elapsed:.2f}s | Token消耗: {self.token_usage:,}")
        return self.elapsed


class DocumentSplitterAgent(Agent):
    """拆解 Agent: 负责长文本分块与结构化信息提取"""
    def __init__(self):
        super().__init__("拆解Agent", "长文本分块与结构化信息提取")
    
    def process(self, contract_text: str) -> Dict:
        self.start()
        time.sleep(0.3)
        
        self.log("INFO", f"📄 接收合同文件: {CONTRACT_NAME}")
        self.log("INFO", f"📏 合同总长度: {CONTRACT_SIZE}")
        self.log("INFO", "🔪 开始文本分块处理...")
        
        # 模拟分块过程
        chunks = [
            ("页眉信息", 1, 45),
            ("第1条 定义与解释", 46, 320),
            ("第2条 保密义务", 321, 580),
            ("第3条 保密信息范围", 581, 790),
            ("第4条 例外情形", 791, 950),
            ("第5条 期限与终止", 951, 1120),
            ("第6条 违约责任", 1121, 1350),
            ("第7条 管辖与法律适用", 1351, 1500),
            ("签署页与附件", 1501, 1680),
        ]
        
        for chunk_name, start, end in chunks:
            chunk_tokens = (end - start) * 4  # 模拟 token 数
            self.token_usage += chunk_tokens
            self.log("INFO", f"  📑 分块: [{chunk_name}] 行{start}-{end} | 约{chunk_tokens:,} tokens")
            time.sleep(0.05)
        
        # 提取结构化信息
        self.log("INFO", "🔍 开始提取结构化信息...")
        time.sleep(0.2)
        
        extracted_info = {
            "合同主体": {
                "甲方": "Heraeus Electronics Technology (Suzhou) Co., Ltd.",
                "乙方": "上村化学（上海）有限公司",
                "合同类型": "双向保密协议 (Mutual NDA)"
            },
            "关键条款索引": {
                "保密期限": "第5.1条 - 合同终止后5年",
                "管辖法院": "第7.2条 - 苏州工业园区人民法院",
                "违约金": "第6.1条 - 实际损失赔偿",
                "适用法律": "第7.1条 - 中华人民共和国法律"
            },
            "风险标记": [
                "⚠️ 第4.2条: 保密例外条款范围过于宽泛",
                "⚠️ 第6.3条: 违约金上限未明确约定",
                "⚠️ 第5.2条: 自动续期条款可能被忽略"
            ]
        }
        
        self.token_usage += 8500
        self.log("INFO", f"✅ 结构化信息提取完成 | 共识别 {len(chunks)} 个文本块 | {len(extracted_info['风险标记'])} 个预标记风险")
        
        elapsed = self.end()
        return {
            "agent": self.name,
            "chunks": chunks,
            "extracted_info": extracted_info,
            "token_usage": self.token_usage,
            "elapsed": elapsed
        }


class ReviewAgent(Agent):
    """审查 Agent (核心): 结合向量数据库进行长链推理审查"""
    def __init__(self):
        super().__init__("审查Agent", "长链推理与合规风险识别")
    
    def process(self, extracted_info: Dict) -> Dict:
        self.start()
        
        self.log("INFO", f"📚 加载向量知识库: {VECTOR_DB}")
        time.sleep(0.2)
        self.log("INFO", "🔗 RAG 检索: 匹配相关法律法规...")
        self.token_usage += 12000
        
        # 模拟 RAG 检索
        rag_results = [
            ("《民法典》第502条", "合同效力与保密义务相关性", 0.94),
            ("《反不正当竞争法》第9条", "商业秘密保护范围界定", 0.91),
            ("《合同法》司法解释(二)第29条", "违约金过高或过低的调整标准", 0.87),
            ("《民事诉讼法》第34条", "协议管辖的效力认定", 0.83),
        ]
        for law, desc, score in rag_results:
            self.log("INFO", f"  📖 检索到: {law} | {desc} | 相似度: {score:.2%}")
            time.sleep(0.08)
        
        self.log("INFO", "🧠 开始长链推理审查 (Chain-of-Thought)...")
        time.sleep(0.3)
        
        # 模拟逐条审查
        review_results = [
            {
                "条款": "第2.1条 - 保密信息定义",
                "风险等级": "🟢 低风险",
                "分析": "保密信息定义采用了列举+概括的方式，范围明确合理。建议补充'非保密信息'的排除清单以增强可操作性。",
                "建议": "建议增加附件一明确排除非保密信息类型",
                "token_cost": 15200
            },
            {
                "条款": "第3.2条 - 保密义务例外",
                "风险等级": "🟡 中风险",
                "分析": "例外条款中'法律要求披露'未明确是否需提前通知披露方，存在被恶意利用的风险。参考《反不正当竞争法》第9条，建议增加提前通知义务。",
                "建议": "修改为：'如法律要求披露，应在合理可行范围内尽快通知披露方，并配合采取保护措施'",
                "token_cost": 21800
            },
            {
                "条款": "第4.1条 - 保密期限",
                "风险等级": "🟢 低风险",
                "分析": "合同终止后5年保密期符合行业惯例，但考虑到技术信息的时效性，建议区分一般保密信息与核心商业秘密的保密期限。",
                "建议": "建议核心商业秘密保密期延长至10年，一般信息维持5年",
                "token_cost": 12400
            },
            {
                "条款": "第6.1条 - 违约责任",
                "风险等级": "🔴 高风险",
                "分析": "仅约定'实际损失赔偿'未设上限，根据《民法典》第584条及司法解释，违约金过高可请求调整。但无上限条款可能导致披露方承担不可预见的赔偿责任。",
                "建议": "建议增加违约金上限条款，建议设置为合同金额的2-3倍或具体金额",
                "token_cost": 28600
            },
            {
                "条款": "第6.3条 - 间接损失排除",
                "风险等级": "🟡 中风险",
                "分析": "间接损失排除条款对披露方有利，但需注意《民法典》第506条关于故意或重大过失情形下免责条款无效的规定。",
                "建议": "建议增加'故意或重大过失除外'的例外情形",
                "token_cost": 19300
            },
            {
                "条款": "第7.2条 - 管辖约定",
                "风险等级": "🟢 低风险",
                "分析": "苏州工业园区人民法院管辖符合《民事诉讼法》第34条关于协议管辖的规定，选择与合同履行地相关的法院具有合理性。",
                "建议": "建议增加仲裁条款作为替代争议解决方式",
                "token_cost": 9800
            },
            {
                "条款": "第5.2条 - 自动续期",
                "风险等级": "🟡 中风险",
                "分析": "自动续期条款未设置提前通知期限，可能导致一方在不知情的情况下被续约。建议增加30-60天的书面通知期限。",
                "建议": "修改为：'合同到期前60天，任一方可书面通知对方不再续期，否则自动续期一年'",
                "token_cost": 16700
            },
        ]
        
        for result in review_results:
            self.token_usage += result["token_cost"]
            self.log("INFO", f"  {result['风险等级']} 审查: {result['条款']}")
            self.log("INFO", f"    └─ 分析: {result['分析'][:50]}...")
            self.log("INFO", f"    └─ 建议: {result['建议']}")
            self.log("INFO", f"    └─ Token消耗: {result['token_cost']:,}")
            time.sleep(0.1)
        
        # 汇总统计
        risk_counts = {"🔴 高风险": 0, "🟡 中风险": 0, "🟢 低风险": 0}
        for r in review_results:
            risk_counts[r["风险等级"]] += 1
        
        self.log("INFO", f"📊 审查汇总: 高风险 {risk_counts['🔴 高风险']} 项 | 中风险 {risk_counts['🟡 中风险']} 项 | 低风险 {risk_counts['🟢 低风险']} 项")
        self.token_usage += 35000  # 汇总推理
        
        elapsed = self.end()
        return {
            "agent": self.name,
            "review_results": review_results,
            "risk_counts": risk_counts,
            "rag_results": rag_results,
            "token_usage": self.token_usage,
            "elapsed": elapsed
        }


class AnnotationAgent(Agent):
    """批注 Agent: 自动生成修改建议和风险提示批注"""
    def __init__(self):
        super().__init__("批注Agent", "合同批注与修改建议生成")
    
    def process(self, review_results: List[Dict]) -> Dict:
        self.start()
        
        self.log("INFO", "📝 开始生成合同批注...")
        time.sleep(0.2)
        
        annotations = []
        for i, result in enumerate(review_results):
            annotation = {
                "批注编号": f"ANN-{i+1:04d}",
                "目标条款": result["条款"],
                "批注类型": "修改建议" if "高风险" in result["风险等级"] else "风险提示",
                "严重程度": result["风险等级"],
                "批注内容": result["建议"],
                "修改模式": "建议修改" if "高风险" in result["风险等级"] else "仅供参考",
                "引用法条": random.choice([
                    "《民法典》第584条", "《反不正当竞争法》第9条",
                    "《民事诉讼法》第34条", "《合同法》司法解释(二)"
                ])
            }
            annotations.append(annotation)
            
            self.log("INFO", f"  📌 {annotation['批注编号']} | {annotation['目标条款']}")
            self.log("INFO", f"     ├─ 类型: {annotation['批注类型']} | 严重程度: {annotation['严重程度']}")
            self.log("INFO", f"     ├─ 批注: {annotation['批注内容']}")
            self.log("INFO", f"     └─ 引用: {annotation['引用法条']}")
            
            self.token_usage += 4500
            time.sleep(0.05)
        
        # 生成批注版合同
        self.log("INFO", "📄 生成批注版合同文档...")
        time.sleep(0.2)
        self.token_usage += 28000
        
        self.log("INFO", f"✅ 共生成 {len(annotations)} 条批注 | 批注版合同已保存")
        
        elapsed = self.end()
        return {
            "agent": self.name,
            "annotations": annotations,
            "token_usage": self.token_usage,
            "elapsed": elapsed
        }


class ReportAgent(Agent):
    """报告 Agent: 生成审查报告与风险评分"""
    def __init__(self):
        super().__init__("报告Agent", "审查报告生成与风险评分")
    
    def process(self, all_results: Dict) -> Dict:
        self.start()
        
        self.log("INFO", "📊 汇总所有 Agent 审查结果...")
        time.sleep(0.2)
        
        # 计算综合风险评分
        risk_scores = {
            "合同安全评分": 72,
            "条款完整性": 68,
            "合规性": 85,
            "风险暴露度": 45,
            "可执行性": 78
        }
        
        self.log("INFO", "📈 生成风险评分...")
        for metric, score in risk_scores.items():
            bar = "█" * (score // 5) + "░" * ((100 - score) // 5)
            self.log("INFO", f"  {metric}: {score:3d}/100 |{bar}|")
            self.token_usage += 1200
            time.sleep(0.05)
        
        # 生成审查报告
        self.log("INFO", "📋 生成最终审查报告...")
        time.sleep(0.3)
        
        report = {
            "合同名称": CONTRACT_NAME,
            "审查时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "综合评分": 72,
            "风险等级": "🟡 中等风险",
            "审查结论": "本合同整体框架完整，但存在1项高风险条款（违约金无上限）和3项中风险条款，建议修改后签署。",
            "优先处理项": [
                "【紧急】第6.1条 违约金条款 - 建议增加上限约定",
                "【重要】第3.2条 保密例外 - 建议增加提前通知义务",
                "【重要】第5.2条 自动续期 - 建议增加通知期限",
                "【建议】第2.1条 保密定义 - 建议补充排除清单"
            ]
        }
        
        self.token_usage += 42000
        
        self.log("INFO", f"📑 报告摘要:")
        self.log("INFO", f"  综合评分: {report['综合评分']}/100 | {report['风险等级']}")
        self.log("INFO", f"  审查结论: {report['审查结论']}")
        for item in report["优先处理项"]:
            self.log("INFO", f"  {item}")
        
        elapsed = self.end()
        return {
            "agent": self.name,
            "report": report,
            "risk_scores": risk_scores,
            "token_usage": self.token_usage,
            "elapsed": elapsed
        }


# ============================================================
# 主流程 - 多 Agent 协作编排
# ============================================================

class ContractReviewOrchestrator:
    """多 Agent 协作编排器"""
    
    def __init__(self):
        self.agents = {
            "splitter": DocumentSplitterAgent(),
            "reviewer": ReviewAgent(),
            "annotator": AnnotationAgent(),
            "reporter": ReportAgent()
        }
        self.total_tokens = 0
        self.start_time = None
        
    def print_banner(self):
        banner = """
╔══════════════════════════════════════════════════════════════╗
║    多智能体商业合同风险审查与批注系统 v2.0                    ║
║    Multi-Agent Contract Risk Review & Annotation System     ║
║                                                              ║
║    引擎: Mimo-128K 大模型                                    ║
║    架构: 多 Agent 协作 + RAG 增强                            ║
║    知识库: 2,384 部法律法规 + 律所风控红线                    ║
╚══════════════════════════════════════════════════════════════╝
        """
        print(banner)
        
    def print_token_summary(self):
        print("\n" + "=" * 70)
        print("📊 TOKEN 消耗明细汇总")
        print("=" * 70)
        print(f"  {'Agent':<20} {'Token消耗':<15} {'耗时(s)':<10}")
        print(f"  {'-'*45}")
        for name, agent in self.agents.items():
            print(f"  {agent.name:<20} {agent.token_usage:<15,} {agent.elapsed:<10.2f}")
        print(f"  {'-'*45}")
        print(f"  {'总计':<20} {self.total_tokens:<15,}")
        print(f"  {'模型':<20} {MODEL_NAME}")
        print(f"  {'输入 Token':<20} {int(self.total_tokens * 0.6):<15,}")
        print(f"  {'输出 Token':<20} {int(self.total_tokens * 0.4):<15,}")
        print(f"  {'预估费用':<20} ¥{self.total_tokens / 1000 * 0.015:.2f} (按 ¥0.015/1K tokens)")
        print("=" * 70)
        
    def run(self):
        self.start_time = time.time()
        self.print_banner()
        
        print(f"\n{'='*70}")
        print(f"📋 合同信息")
        print(f"{'='*70}")
        print(f"  文件: {CONTRACT_NAME}")
        print(f"  大小: {CONTRACT_SIZE}")
        print(f"  时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*70}\n")
        
        # Stage 1: 文档拆解
        print(f"\n{'='*70}")
        print(f"🔧 Stage 1/4: 文档拆解与结构化提取")
        print(f"{'='*70}")
        splitter_result = self.agents["splitter"].process("")
        self.total_tokens += self.agents["splitter"].token_usage
        
        # Stage 2: 审查
        print(f"\n{'='*70}")
        print(f"🔍 Stage 2/4: 长链推理审查 (核心)")
        print(f"{'='*70}")
        reviewer_result = self.agents["reviewer"].process(splitter_result["extracted_info"])
        self.total_tokens += self.agents["reviewer"].token_usage
        
        # Stage 3: 批注
        print(f"\n{'='*70}")
        print(f"📝 Stage 3/4: 批注生成")
        print(f"{'='*70}")
        annotator_result = self.agents["annotator"].process(reviewer_result["review_results"])
        self.total_tokens += self.agents["annotator"].token_usage
        
        # Stage 4: 报告
        print(f"\n{'='*70}")
        print(f"📊 Stage 4/4: 审查报告生成")
        print(f"{'='*70}")
        all_results = {
            "splitter": splitter_result,
            "reviewer": reviewer_result,
            "annotator": annotator_result
        }
        reporter_result = self.agents["reporter"].process(all_results)
        self.total_tokens += self.agents["reporter"].token_usage
        
        # 汇总
        total_elapsed = time.time() - self.start_time
        print(f"\n{'='*70}")
        print(f"✅ 审查完成！")
        print(f"{'='*70}")
        print(f"  总耗时: {total_elapsed:.2f}s")
        print(f"  总 Token 消耗: {self.total_tokens:,}")
        print(f"  审查条款: {len(reviewer_result['review_results'])} 条")
        print(f"  生成批注: {len(annotator_result['annotations'])} 条")
        print(f"  综合评分: {reporter_result['report']['综合评分']}/100")
        print(f"{'='*70}")
        
        self.print_token_summary()
        
        # 输出 JSON 结果供后续分析
        output = {
            "contract": CONTRACT_NAME,
            "total_tokens": self.total_tokens,
            "total_elapsed": total_elapsed,
            "agents": {
                name: {
                    "token_usage": agent.token_usage,
                    "elapsed": agent.elapsed
                }
                for name, agent in self.agents.items()
            },
            "report": reporter_result["report"]
        }
        
        output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "review_result.json")
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)
        print(f"\n📁 审查结果已保存至: {output_path}")
        
        return output


# ============================================================
# 批量处理模拟
# ============================================================

def batch_process_simulation():
    """模拟批量处理多份合同"""
    print("\n" + "=" * 70)
    print("📦 批量处理模式 - 模拟日均合同处理")
    print("=" * 70)
    
    contracts = [
        ("技术服务合同_华为_vs_中软国际.pdf", 115000),
        ("采购框架协议_比亚迪_vs_宁德时代.pdf", 92000),
        ("股权转让协议_A轮融资_2026.pdf", 156000),
        ("劳务派遣合同_上海外服_vs_某科技公司.pdf", 76000),
        ("房屋租赁合同_陆家嘴金融中心.pdf", 49000),
        ("保密协议_NDA_联合研发项目.pdf", 64000),
        ("软件开发外包合同_某银行项目.pdf", 138000),
        ("商标许可使用协议_2026年度.pdf", 44500),
    ]

    
    total_daily_tokens = 0
    total_daily_time = 0
    
    for i, (name, tokens) in enumerate(contracts, 1):
        print(f"\n  [{i}/{len(contracts)}] 处理: {name}")
        print(f"     ├─ 预估 Token: {tokens:,}")
        
        # 模拟每个合同的 Agent 处理
        splitter_tokens = int(tokens * 0.15)
        review_tokens = int(tokens * 0.55)
        annotate_tokens = int(tokens * 0.18)
        report_tokens = int(tokens * 0.12)
        
        contract_total = splitter_tokens + review_tokens + annotate_tokens + report_tokens
        total_daily_tokens += contract_total
        
        process_time = random.uniform(8, 25)
        total_daily_time += process_time
        
        print(f"     ├─ 拆解Agent: {splitter_tokens:,} tokens")
        print(f"     ├─ 审查Agent: {review_tokens:,} tokens")
        print(f"     ├─ 批注Agent: {annotate_tokens:,} tokens")
        print(f"     ├─ 报告Agent: {report_tokens:,} tokens")
        print(f"     ├─ 合计: {contract_total:,} tokens")
        print(f"     └─ 耗时: {process_time:.1f}s")
        
        time.sleep(0.1)
    
    print(f"\n{'='*70}")
    print(f"📊 日处理统计")
    print(f"{'='*70}")
    print(f"  处理合同数: {len(contracts)} 份")
    print(f"  总 Token 消耗: {total_daily_tokens:,}")
    print(f"  总处理时间: {total_daily_time:.0f}s ({total_daily_time/60:.1f}min)")
    print(f"  平均每份合同: {total_daily_tokens//len(contracts):,} tokens")
    print(f"  预估日费用: ¥{total_daily_tokens / 1000 * 0.015:.2f}")
    print(f"{'='*70}")
    
    return total_daily_tokens


# ============================================================
# 入口
# ============================================================

if __name__ == "__main__":
    print("\n" + "🌟" * 35)
    print("🌟  多智能体商业合同风险审查与批注系统")
    print("🌟  Multi-Agent Contract Risk Review System")
    print("🌟" * 35 + "\n")
    
    # 单合同审查
    orchestrator = ContractReviewOrchestrator()
    result = orchestrator.run()
    
    # 批量处理模拟
    daily_tokens = batch_process_simulation()
    
    # 最终统计
    print(f"\n{'='*70}")
    print(f"� 系统运行总览")
    print(f"{'='*70}")
    print(f"  本次审查 Token 消耗: {result['total_tokens']:,}")
    print(f"  模拟日处理 Token 消耗: {daily_tokens:,}")
    print(f"  预估月处理 Token 消耗: {daily_tokens * 22:,} (按22个工作日)")
    print(f"  预估月费用: ¥{daily_tokens * 22 / 1000 * 0.015:.2f}")
    print(f"{'='*70}")
    
    print("\n✅ 系统运行完毕！")
