<div align="center">

# Shared and separable motor learning

**Reconciling transfer, dissociation and error attribution**

JiaHao Wu · XinYan DING · Long Zeng  
Tsinghua Shenzhen International Graduate School, Tsinghua University

[English manuscript](manuscript/Article_File.pdf) · [中文论文](manuscript/Perspective_ZH.pdf) · [Evidence atlas](manuscript/Supplementary_Info.pdf) · [中文证据图谱](manuscript/Evidence_Atlas_ZH.pdf)

[![Scenes from the film show a participant reaching with a robot handle, the sideways displacement, a cursor perturbation and the prediction test.](media/previews/film.gif)](https://github.com/WUJIAHAO-HKU/Shared-and-separable-motor-learning-reconciling-transfer-dissociation-and-error-attribution/raw/refs/heads/main/media/Shared_and_Separable_Motor_Learning_EN.mp4)

**[▶ Full English film · 3 min 59 s](https://github.com/WUJIAHAO-HKU/Shared-and-separable-motor-learning-reconciling-transfer-dissociation-and-error-attribution/raw/refs/heads/main/media/Shared_and_Separable_Motor_Learning_EN.mp4)**　 · 　[▶ 中文完整版 · 3 分 59 秒](https://github.com/WUJIAHAO-HKU/Shared-and-separable-motor-learning-reconciling-transfer-dissociation-and-error-attribution/raw/refs/heads/main/media/Shared_and_Separable_Motor_Learning_ZH.mp4)　 · 　[▶ Data film · 1 min 28 s](https://github.com/WUJIAHAO-HKU/Shared-and-separable-motor-learning-reconciling-transfer-dissociation-and-error-attribution/raw/refs/heads/main/media/Force_Data.mov)

</div>

A robot pushes your hand right each time you reach. With practice, you start pushing left before your hand drifts. Practice can also change how much extra force you use when the cursor suddenly jumps. **Suppose the change in your correction fades first. Does that tell us you learned the two responses separately?**

A simulation shows how the same learning can produce that difference. If correction draws more on what fades quickly, its force will fall sooner even when both actions follow the same rules for forgetting. We then ask what two published human studies can tell us, and which measurement could distinguish the explanations that remain.

## One experiment, two ways to measure learning

<table>
<tr><td width="50%"><a href="manuscript/figures/Figure_1.pdf"><img src="media/previews/figure-1.png" alt="Four experiments arranged by the question each answers about learning"></a></td><td width="50%"><a href="manuscript/figures/Figure_2.pdf"><img src="media/previews/figure-2.png" alt="A robot handle, force channel and displaced cursor illustrate two probes after training"></a></td></tr>
<tr><td valign="top"><strong>01 · What transfers?</strong><br>Learning can carry over to another action. The pattern depends on what the participant saw or felt, the order of disturbances and the conditions at test.</td><td valign="top"><strong>02 · How are the forces measured?</strong><br>On one reach, a narrow channel holds the hand straight and records the sideways force exerted in advance. On another, a cursor jump elicits a correction.</td></tr>
</table>

## Why two forces can tell different stories

<table>
<tr><td width="50%"><a href="manuscript/figures/Figure_3.pdf"><img src="media/previews/figure-3.png" alt="Constructed model outputs decay at different apparent rates under common retention rules"></a></td><td width="50%"><a href="manuscript/figures/Figure_4.pdf"><img src="media/previews/figure-4.png" alt="Predictions frozen in one study plotted against group and individual records from the other study"></a></td></tr>
<tr><td valign="top"><strong>03 · A simulated counterexample</strong><br>Both forces fall after practice. Their ratio rises because correction draws more heavily on the part that fades first. The proportions in this example are chosen to demonstrate the mechanism.</td><td valign="top"><strong>04 · A test in another group</strong><br>Fit one study, predict the other, then switch. In both directions, allowing change at two rates improved prediction mainly for the force applied in advance.</td></tr>
</table>

The two force-field studies each contributed 12 participants. In one, the cursor showed the sideways deviation of the hand during training. In the other, it hid that deviation during the reach. The models were fitted and tuned in the source study. Target post-exposure forces were held out. [Study data and extraction](public_data/README.md) · [Participant prediction scores](analysis/crossstudy_scores.csv)

## What could distinguish the explanations?

<table>
<tr><td width="50%"><a href="manuscript/figures/Figure_5.pdf"><img src="media/previews/figure-5.png" alt="Confusion matrix for known simulated learning rules and model comparisons on held-out human data"></a></td><td width="50%"><a href="manuscript/figures/Figure_6.pdf"><img src="media/previews/figure-6.png" alt="Active and robot-guided hand localization, with individual observations across visibility conditions"></a></td></tr>
<tr><td valign="top"><strong>05 · Can the forces identify the rule?</strong><br>With the generating rule known, fitting recovered 41 of 80 simulated records. The two models allowing two rates were mistaken for each other in five of 20 cases in each direction.</td><td valign="top"><strong>06 · What does the hand feel?</strong><br>Across 90 people, letting participants see their hand changed the active-minus-passive localization contrast by an estimated 1.52° relative to controls (95% interval −0.14° to 3.13°). Independent calibration would help interpret that contrast.</td></tr>
</table>

**The next test is a prediction about a break in practice.** Give both models the same training records. Choose a waiting time at which their predictions diverge, set those predictions aside, and then measure both forces on separate first probes after matched practice. This is the proposed human experiment. [Experiment-selection rules](evidence/experiment_rules_bilingual.json) · [32 evidence records](evidence/evidence_map_bilingual.json)

## Reproduce the results

From the repository root, these commands reconstruct held-out predictions from the 32 saved fits, recompute participant scores and check the model-recovery matrix against all 80 simulated records.

```bash
python -m pip install -r requirements.txt
python reproduce.py --mode verify
```

To rerun parameter fitting, use `python reproduce.py --mode full` in a fresh checkout. Full mode writes derived results and retrieves four hash-checked localization files from OSF. The manuscript and evidence atlas build with XeLaTeX from the manuscript directory. [Tested environment](environment.json) · [Build instructions](manuscript/README_LATEX.txt)

- **Follow a plotted point** through the [panel-level data](figure_source_data/), [frozen predictions](analysis/crossstudy_predictions.npz) and [analysis scripts](analysis/).
- **Edit a figure** using the [six PowerPoint files](editable_figures/) or inspect the [plotting inputs and scripts](figure_sources/).
- **Trace an experiment** through the [bilingual evidence records](evidence/) and the [source bibliography](manuscript/references.bib).
- **Rebuild the short data film** on Windows with Segoe UI and Georgia installed. Run `python -m pip install imageio-ffmpeg` and `python media/render_data_movie.py`.
- **Consult the earlier edition** in the [18 November archive](archive/2026-11-18/README.md).

## Data and illustration credits

The human force measurements come from Franklin and Franklin (2021, 2023). The localization measurements come from Gastrock and colleagues (2020). The source records, redistribution terms and retrieval instructions accompany the data. The laboratory photograph in the film is credited to Ulrich Benz / TUM. [Data provenance](public_data/README.md)

AI-assisted illustrations and film reenactments depict the apparatus and actions. Quantitative curves, participant observations and recovery counts come from the deposited measurements and model outputs. The manuscript describes the assistance used in drafting and code preparation. [Manuscript disclosure](manuscript/Article_File.pdf)
