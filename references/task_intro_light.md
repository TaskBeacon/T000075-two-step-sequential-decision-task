# 两步序列决策任务：基于模型规划与无模型强化学习的行为分离及其解释边界

人类在动态环境中的选择既可依赖已强化的动作价值，也可利用环境转移结构推演远期结果。二者常分别以无模型强化学习（model-free reinforcement learning）和基于模型强化学习（model-based reinforcement learning）表述。传统结果贬值范式能够区分目标导向与习惯性控制，却难以在同一连续任务中逐试次估计两类计算影响。两步序列决策任务（two-step sequential decision task；亦称 two-stage Markov decision task）通过正交操纵上一试次的奖励结果与常见/罕见状态转移，为这一测量问题提供了可计算的行为对比（Daw et al., 2011）。该范式现已用于研究规划的认知成本、发展变化、强迫症状及神经表征，但“基于模型”等同于“目标导向”、“无模型”等同于“习惯”的强解释并非由任务结果自动保证。任务知识、简化策略、模型设定与测量信度都会改变所得参数的含义（Akam et al., 2015; Feher da Silva & Hare, 2020）。

## 1. 范式提出与理论背景

Daw 等（2011）将序列决策构造成两级马尔可夫过程：第一阶段动作以稳定但概率性的方式通向两个第二阶段状态，第二阶段动作的奖励概率则随时间缓慢漂移。稳定转移使参与者能够形成“动作将通向何种状态”的内部模型，漂移奖励又要求持续更新第二阶段价值。因此，最优选择需把状态转移知识与近期奖励经验结合，而简单的动作—奖励缓存无法在罕见转移后立即作出同样调整。原始研究的贡献在于把两种控制方式放入同一任务并建立混合强化学习模型，同时以功能磁共振成像（functional magnetic resonance imaging, fMRI）检验相应价值与预测误差信号。

该范式随后经历了两类关键方法修正。其一，研究者发现单试次“停留”分析可能受扩展无模型策略、动作序列和跨试次状态关联影响；任务结构的细小改动也可能使无模型代理产生貌似基于模型的奖励×转移交互（Akam et al., 2015）。其二，规划是否被采用取决于收益相对认知成本。提高基于模型控制的实际回报可增加其使用，说明混合权重既反映能力差异，也反映策略部署（Kool et al., 2016）。更充分的结构说明可使行为近乎完全符合基于模型推断，而错误任务模型又能在标准混合模型中表现为“无模型成分”（Feher da Silva & Hare, 2020）。因此，该任务更适合检验转移结构如何影响选择，而不宜把一个权重参数直接视作纯粹习惯倾向。

## 2. 任务逻辑、流程与核心指标

经典试次从两个第一阶段选项开始。每一选项以约 70% 概率进入其常见第二阶段状态、以约 30% 概率进入另一状态；两个第一阶段选项的常见状态相反。到达第二阶段后，参与者再次二选一，并按该动作当前的伯努利概率获得二元奖励。四个第二阶段动作的奖励概率通常独立执行高斯随机游走，并在预设上下界反射，使当前最优动作缓慢改变。参与者需学习或被告知稳定转移结构，同时跟踪非平稳奖励率（Daw et al., 2011）。不同研究在说明方式、练习量、奖励/损失、试次数、反应时限及转移学习要求上存在变体，跨研究比较必须保留这些设计差异。

最常用的模型无关指标是第一阶段停留概率，即当前试次是否重复上一完成试次的第一阶段动作。无模型更新预测奖励后更倾向重复、未奖励后更倾向转换，不论此前转移类型为何，表现为奖励主效应。基于模型更新会利用转移结构：常见转移后奖励促进停留，罕见转移后奖励反而促进转换；未奖励条件呈相反关系，表现为奖励×转移交互。该交互是规划影响的描述性指标，而非基于模型控制的充分证明。混合强化学习模型进一步估计学习率、选择随机性、资格迹和基于模型权重；多试次逻辑回归可检验更长历史的奖励与转移影响。第二阶段选择准确性、两阶段反应时、遗漏率和总奖励则分别提供价值学习、决策负荷、任务投入及表现结果的信息。

反应时能够补充选择数据。罕见转移需要重新定向至非预期状态，第二阶段反应减慢可表征对转移结构的敏感性；将这一指标与第一阶段选择联合建模可改善部分基于模型估计的参数恢复与稳定性（Shahar et al., 2019）。但反应时也受运动速度、视觉辨认和速度—准确权衡影响，不能单独解释为规划。

## 3. 主要行为与神经科学发现

### 3.1 规划、认知资源与策略选择

群体水平研究通常观察到奖励主效应和奖励×转移交互并存，支持选择同时受直接强化史与转移结构影响（Daw et al., 2011）。这种平衡具有状态依赖性：急性压力相关的基于模型下降主要出现在工作记忆容量较低者，提示维持和运算任务模型需要执行资源（Otto et al., 2013）；当任务使规划的额外收益更明确时，参与者会增加基于模型控制，说明计算成本—收益权衡参与策略选择（Kool et al., 2016）。这些结果支持“规划依赖认知资源”的判断，但不能据此把无模型反应一概认定为僵化习惯，因为参与者可能在充分理解结构后仍基于成本理性地减少规划。

发展研究显示，从儿童期到成年早期，奖励×转移交互总体增强，且这一趋势与工作记忆和抽象推理的发展相联系（Decker et al., 2016）。线上复现得到相近的年龄趋势，并表明经适当说明、设备控制和数据筛选后，儿童青少年的网页数据可保留主要效应（Nussenbaum et al., 2020）。健康老年人的网页与实验室估计也可相近，但老年组相对青年组表现出较弱的目标导向选择（Ito et al., 2021）。年龄差异仍可能同时包含任务理解、处理速度和技术熟悉度，不能仅归于单一强化学习系统的成熟或衰退。

### 3.2 fMRI 与 EEG 所揭示的计算阶段

fMRI 证据表明，两类计算并非对应彼此隔离的脑区。Daw 等（2011）发现腹侧纹状体奖励预测误差信号同时包含无模型与基于模型成分，其混合比例与行为选择相呼应；该结果支持价值计算的整合，但相关 BOLD 信号不能证明纹状体对规划具有因果作用。采用可解码路径表征的序列任务进一步显示，基于模型选择较强时，决策阶段可检测到未来状态的前瞻性神经表征，提示规划可能通过预激活候选路径实现（Doll et al., 2015）。这类空间模式结果说明何种信息在选择时可被读取，仍不能排除共同注意或记忆过程。

脑电图（electroencephalography, EEG）把转移与结果加工分离到更细的时间尺度。两步任务中可依次识别状态预测误差、基于模型与无模型奖励预测误差以及价值更新相关活动，表明结果期信号并非单一无模型误差（Sambrook et al., 2018）。在强迫特质研究中，较强基于模型规划与罕见转移引起的反应时和后部 α 功率敏感性相关；强迫水平较高者的这些结构敏感性较弱，而 P300 并未呈现相同关联（Seow et al., 2021）。该结果把行为差异定位到任务结构表征，但头皮功率的来源定位和横断面症状关联均不足以支持因果或诊断结论。

## 4. 范式发展与主要应用

两步任务在计算精神病学中的应用由病例组比较逐渐转向跨诊断维度。大样本研究发现，基于模型规划降低与“强迫行为—侵入性思维”维度相关，而与传统诊断类别的对应较弱（Gillan et al., 2016）。后续实验指出，明确说明任务结构可显著增强各组的基于模型行为；部分强迫相关差异可能来自内部任务模型形成不足，而非单纯的控制系统仲裁异常（Castro-Rodrigues et al., 2022）。近期采用需自主学习转移结构的变体进一步把强迫维度与结构学习较慢及内部模型不确定性联系起来（Sookud et al., 2026）。这些研究共同支持对计算来源作更细区分，也说明群体相关不能转化为个体诊断。

远程与高频测量扩展了范式的样本覆盖。移动端游戏化研究通过改变任务结构与试次数检验效度，表明经任务优化和大样本估计，较短版本仍可恢复规划与强迫特质之间的小效应（Donegan et al., 2023）。然而，短时测量适用于群体关联并不意味着适合个体分型；设备时延、屏幕布局、说明理解和参与环境都需在研究设计中控制。

## 5. 测量效度、可靠性与解释边界

该任务的构念效度首先取决于参与者是否拥有研究者假设的任务模型。奖励×转移交互能够证明选择利用了转移信息，却不能唯一识别前瞻搜索；错误结构信念、简化规则和更复杂的无模型信用分配均可产生偏离标准混合模型的模式（Akam et al., 2015; Feher da Silva & Hare, 2020）。主动推断模型在部分公开数据集上优于传统混合模型，并揭示信息寻求可能解释额外变异，但原任务未正交操纵奖励与信息价值，尚不能把探索成分可靠分离（Gijsen et al., 2022）。研究应报告说明与理解检验，并以模型模拟、参数恢复和后验预测比较候选机制。

可靠性必须与群体效应可重复性区分。两步任务稳定地产生群体平均交互，不保证个体排序稳定。重测研究显示，基于模型参数的可靠性可随层级估计、参数化和数据清理方法从很低变化至较高水平；不考虑参数层级和有限试次信息会显著降低稳定性（Brown et al., 2020）。联合选择与反应时可改善部分模型无关指标及参数恢复，但并非所有潜变量都同步获得高重测信度（Shahar et al., 2019）。用于个体差异或临床预测时，应预注册排除规则、进行模型可识别性检验，并报告置信区间或后验不确定性。

因而，最稳健的解释单位是“特定任务操作下转移结构对选择的增量影响”。把该指标进一步解释为目标导向能力、习惯倾向或精神病理机制，需要来自结果贬值、结构知识测验、纵向设计或干预研究的汇聚证据。奖励概率漂移、时限、练习、反馈显著性及样本认知能力都会改变策略部署；不同版本的参数不可在缺少测量等值证据时直接比较。

## 6. TaskBeacon 中的任务实现

### 6.1 任务资源与访问入口

| 资源 | ID | 用途 | 地址 |
|---|---|---|---|
| 完整行为实验实现 | T000075 | PsychoPy/PsyFlow 本地研究任务 | [源代码](https://github.com/TaskBeacon/T000075-two-step-sequential-decision-task) |
| 浏览器配套实现 | H000075 | 行为型网页体验与远程运行源码 | [源代码](https://github.com/TaskBeacon/H000075-two-step-sequential-decision-task) |
| 公共运行入口 | H000075 | 在共享网页运行器中体验任务 | [在线运行](https://taskbeacon.github.io/psyflow-web/?task=H000075-two-step-sequential-decision-task) |

T000075 为英文行为采集版本，当前仓库标记为草案。H000075 保留同样的练习、计分试次、转移及奖励漂移结构，但以浏览器事件替代本地串口事件；网页运行环境的时序与设备控制不能视为本地 PsychoPy 实验的测量等价证明。

### 6.2 实现流程与关键参数

![TaskBeacon 两步序列决策任务流程](../task_flow.png)

**图 1. TaskBeacon 当前版本的试次与控制流程。** 每次试次依次包含 0.5 s 注视、最长 2.0 s 的第一阶段选择、概率状态转移、最长 2.0 s 的第二阶段选择、1.0 s 结果反馈和 1.0 s 空屏。第一阶段呈现金色卡片，第二阶段进入粉色或蓝色状态并呈现该状态的两张卡片；动作身份在左右位置间伪随机安排，`F`/`J` 分别选择左/右。每个第一阶段动作以 0.70 概率到达其固定常见状态、以 0.30 概率到达另一状态，动作—常见状态映射按参与者编号奇偶平衡。第二阶段四个动作分别按当前概率产生一枚硬币或零；概率初值依次为 0.40、0.60、0.60、0.40，每个计划试次后加入标准差 0.025 的独立高斯漂移，并在 0.25–0.75 处反射。任一选择超时均显示超时反馈；第一阶段超时终止该试次的后续选择。停留指标仅以前一完成两阶段选择的试次为参照。

TaskBeacon 当前版本先执行 50 次练习，再更换卡片并重置独立奖励控制器，完成 3 个区组、每区组 67 次计分试次；计分阶段的奖励概率跨区组连续。实现记录两阶段动作与反应时、转移类型、奖励结果、漂移前后奖励概率以及前一完成试次的预测变量。描述性基于模型指数为 `(CR−CU)−(RR−RU)`，其中 C/R 表示常见/罕见转移，R/U 表示奖励/未奖励；无模型指数为奖励条件与未奖励条件的平均停留率之差。硬币累计用于任务内反馈，现有仓库文件无法确认其是否兑换为实际金钱。

## 参考文献

Akam, T., Costa, R., & Dayan, P. (2015). Simple plans or sophisticated habits? State, transition and learning interactions in the two-step task. *PLOS Computational Biology, 11*(12), e1004648. https://doi.org/10.1371/journal.pcbi.1004648

Brown, V. M., Chen, J., Gillan, C. M., & Price, R. B. (2020). Improving the reliability of computational analyses: Model-based planning and its relationship with compulsivity. *Biological Psychiatry: Cognitive Neuroscience and Neuroimaging, 5*(6), 601–609. https://doi.org/10.1016/j.bpsc.2019.12.019

Castro-Rodrigues, P., Akam, T., Snorasson, I., Camacho, M., Paixão, V., Maia, A., Barahona-Corrêa, J. B., Dayan, P., Simpson, H. B., Costa, R. M., & Oliveira-Maia, A. J. (2022). Explicit knowledge of task structure is a primary determinant of human model-based action. *Nature Human Behaviour, 6*(8), 1126–1141. https://doi.org/10.1038/s41562-022-01346-2

Daw, N. D., Gershman, S. J., Seymour, B., Dayan, P., & Dolan, R. J. (2011). Model-based influences on humans’ choices and striatal prediction errors. *Neuron, 69*(6), 1204–1215. https://doi.org/10.1016/j.neuron.2011.02.027

Decker, J. H., Otto, A. R., Daw, N. D., & Hartley, C. A. (2016). From creatures of habit to goal-directed learners: Tracking the developmental emergence of model-based reinforcement learning. *Psychological Science, 27*(6), 848–858. https://doi.org/10.1177/0956797616639301

Doll, B. B., Duncan, K. D., Simon, D. A., Shohamy, D., & Daw, N. D. (2015). Model-based choices involve prospective neural activity. *Nature Neuroscience, 18*(5), 767–772. https://doi.org/10.1038/nn.3981

Donegan, K. R., Brown, V. M., Price, R. B., Gallagher, E., Pringle, A., Hanlon, A. K., & Gillan, C. M. (2023). Using smartphones to optimise and scale-up the assessment of model-based planning. *Communications Psychology, 1*, Article 31. https://doi.org/10.1038/s44271-023-00031-y

Feher da Silva, C., & Hare, T. A. (2020). Humans primarily use model-based inference in the two-stage task. *Nature Human Behaviour, 4*(10), 1053–1066. https://doi.org/10.1038/s41562-020-0905-y

Gillan, C. M., Kosinski, M., Whelan, R., Phelps, E. A., & Daw, N. D. (2016). Characterizing a psychiatric symptom dimension related to deficits in goal-directed control. *eLife, 5*, e11305. https://doi.org/10.7554/eLife.11305

Gijsen, S., Grundei, M., & Blankenburg, F. (2022). Active inference and the two-step task. *Scientific Reports, 12*, Article 17682. https://doi.org/10.1038/s41598-022-21766-4

Ito, K. L., Cao, L., Reinberg, R., Keller, B., Monterosso, J., Schweighofer, N., & Liew, S.-L. (2021). Validating habitual and goal-directed decision-making performance online in healthy older adults. *Frontiers in Aging Neuroscience, 13*, 702810. https://doi.org/10.3389/fnagi.2021.702810

Kool, W., Cushman, F. A., & Gershman, S. J. (2016). When does model-based control pay off? *PLOS Computational Biology, 12*(8), e1005090. https://doi.org/10.1371/journal.pcbi.1005090

Nussenbaum, K., Scheuplein, M., Phaneuf, C. V., Evans, M. D., & Hartley, C. A. (2020). Moving developmental research online: Comparing in-lab and web-based studies of model-based reinforcement learning. *Collabra: Psychology, 6*(1), Article 17213. https://doi.org/10.1525/collabra.17213

Otto, A. R., Raio, C. M., Chiang, A., Phelps, E. A., & Daw, N. D. (2013). Working-memory capacity protects model-based learning from stress. *Proceedings of the National Academy of Sciences of the United States of America, 110*(52), 20941–20946. https://doi.org/10.1073/pnas.1312011110

Sambrook, T. D., Hardwick, B., Wills, A. J., & Goslin, J. (2018). Model-free and model-based reward prediction errors in EEG. *NeuroImage, 178*, 162–171. https://doi.org/10.1016/j.neuroimage.2018.05.023

Seow, T. X. F., Benoit, E., Dempsey, C., Jennings, M., Maxwell, A., O’Connell, R., & Gillan, C. M. (2021). Model-based planning deficits in compulsivity are linked to faulty neural representations of task structure. *The Journal of Neuroscience, 41*(30), 6539–6550. https://doi.org/10.1523/JNEUROSCI.0031-21.2021

Shahar, N., Hauser, T. U., Moutoussis, M., Moran, R., Keramati, M., NSPN Consortium, & Dolan, R. J. (2019). Improving the reliability of model-based decision-making estimates in the two-stage decision task with reaction-times and drift-diffusion modeling. *PLOS Computational Biology, 15*(2), e1006803. https://doi.org/10.1371/journal.pcbi.1006803

Sookud, S., Martin, I., Gillan, C. M., & Wise, T. (2026). Impaired goal-directed planning in transdiagnostic compulsivity is explained by uncertainty about learned task structure. *Biological Psychiatry: Cognitive Neuroscience and Neuroimaging, 11*(3), 357–365. https://doi.org/10.1016/j.bpsc.2025.10.005
