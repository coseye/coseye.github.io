// Abhay Sharma — General Resume (Typst @preview/basic-resume:0.2.10)
// Build from repo root: python3 scripts/generate-resume-pdf.py

#import "@preview/basic-resume:0.2.10": *

#show: resume.with(
  author: "Abhay Sharma",
  location: "Bangalore, India",
  email: "abhaysharma77334@gmail.com",
  github: "github.com/coseye",
  personal-site: "coseye.github.io",
  accent-color: "#000000",
  font: "New Computer Modern",
  font-size: 8.85pt,
  author-font-size: 20pt,
  paper: "us-letter",
  author-position: center,
  personal-info-position: center,
)

== Summary

Physics (Hons) graduate and AI Engineer with 2+ years building hospital-pilot medical AI (fine-tuning, RAG, calibration) and #box[*ESP32-S3*] wearables at *Medoc Health*, and 3D dermatology vision (*Edebo*) at *Kwasar Lab*.

== Experience

#work(
  title: "AI Engineer (Freelance)",
  location: "Chandigarh, India",
  company: "Kwasar Lab",
  dates: dates-helper(start-date: "Aug 2026", end-date: "Nov 2026"),
)
- Architected *Edebo*, a video-to-3D face pipeline—moving from photogrammetry to *3D~Gaussian~Splatting* + virtual-camera remeshing and dropping redundant frame reordering for *\~3-minute* clinical meshes (*clinic pilot*).
- Scoped model feasibility, training pipelines, and evaluation protocols across client computer-vision deliverables.

#work(
  title: "AI Engineer",
  location: "Chandigarh, India",
  company: "Medoc Health",
  dates: dates-helper(start-date: "Apr 2025", end-date: "Aug 2026"),
)
- Worked with a *5-engineer team* (2 benchmarking, 2 modeling, 1 data evaluation) on system architecture, release gates, and rollout across three *hospital-pilot* product lines.
- Engineered *Medoc Sync*, a wearable camera/voice assistant for doctors—migrating from Raspberry Pi Zero 2 + Pi Camera 3 to an *ESP32-S3* hybrid edge/cloud architecture and cutting latency from *\~10s to \~2s*.
- Built prescription digitization (*OCR + NLP*) for Medoc Sync combining handwriting OCR with doctor–patient conversation context (*94% semantic similarity*) and clinician correction logging, alongside lab-diagnostic classification pipelines.
- Worked on *MedGemma 4B* fine-tuning for diagnostic imaging (*X-ray and ECG* in hospital pilots, MRI in development) with specialist model routing (musculoskeletal abnormality at *0.894 AUROC*) and idle-watchdog GPU serving keeping inference *\<1s*.
- Contributed to a clinical Q&A RAG assistant over *380 medical textbooks* whose re-architected ingestion cut parsing from 5 minutes to 40 seconds per book (*7.5× speedup*).
- Built evaluation harnesses and calibration release gates (*ECE ≤ 0.05*, *triage recall ≥ 0.95*) before clinical release.
- Designed a compact two-piece *3D-printed enclosure* with sparse thermal scheduling, soldering, and assembly for manufacturing.

#work(
  title: "AI & Hardware Intern",
  location: "Chandigarh, India",
  company: "Medoc Health",
  dates: dates-helper(start-date: "Mar 2024", end-date: "Apr 2025"),
)
- Designed systematic testing protocols for computer vision pipelines and medical diagnostic workflows.
- Bridged AI models with embedded hardware and sensor peripherals across early clinical prototypes.

== Projects

#project(
  role: "RPR_ecg-fm",
  name: "PyTorch Reproduction · github.com/coseye/RPR_ecg-fm",
  dates: "Dec 2026",
)
- Built a clean-room PyTorch reproduction of ECG-FM (4.09M params) with WCR self-supervised pretraining (RLM + masked-token W2V + CMSC) on 500 Hz PTB-XL (17 diagnostic & rhythm labels); Fold-10 bootstrap evaluation reaches *0.9345 AUROC / 0.6034 AUPRC* (+0.0384 AUPRC over scratch, +0.0800 AUPRC at 10% labels), plus 3-lead and noise-robustness suites (*13/13* tests).

#project(
  role: "FluxGS Studio",
  name: "Video-to-3DGS Web Service · github.com/coseye/fluxgs-studio",
  dates: "Dec 2026",
)
- Built a self-hosted FastAPI + serial GPU worker (adaptive `ffmpeg` cap → COLMAP 3.13 GPU SfM → Flux-GS → MPEG GPCC `tmc3` → WebGL viewer; *33.02 dB* test PSNR in \~11 min draft / 0.78 MB splat on RTX 3090), shipping idempotent CUDA/GPCC/WebGL worker patches and *23/23* tests.

#project(
  role: "Multi-Stage Electromagnetic Coilgun",
  name: "B.Sc. (Hons) Physics Thesis",
  dates: "May 2025",
)
- Designed and built a multi-stage linear reluctance accelerator with pulsed capacitive discharge banks (29V), optical gate sensing, sequential stage-timing logic to mitigate suck-back, and flyback (_dI/dt_) protection.

== Skills

- *Languages*: Python, C / C++ (Embedded), SQL, Bash
- *AI / ML & Vision*: PyTorch, TensorFlow, OpenCV, Scikit-Learn, Fine-Tuning (MedGemma 4B), RAG, OCR, NLP, Multimodal ML, 3D~Gaussian~Splatting, Photogrammetry, COLMAP, 3DMM, Evaluation & Calibration (ECE)
- *Hardware & Embedded*: ESP32-S3, Raspberry Pi Zero 2, Circuit Design, Soldering & Assembly, 3D~Printing
- *Systems & Infra*: FastAPI, CUDA, Edge AI Optimization, Hybrid Edge/Cloud, Evaluation Harnesses, Linux, Git / GitHub

== Education

#edu(
  institution: "Chandigarh University",
  location: "Mohali, Punjab",
  dates: dates-helper(start-date: "Aug 2021", end-date: "May 2025"),
  degree: "B.Sc. (Honours) in Physics",
)
- *Core Coursework*: Quantum Mechanics, Statistical Physics, Electromagnetism, Applied Electronics, Calculus.
