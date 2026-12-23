export interface ExperienceRole {
  company: string;
  location: string;
  title: string;
  period: string;
  summary: string;
  bullets: string[];
  statusNote?: string;
}

export interface SkillGroup {
  group: string;
  accent: 'cyan' | 'cobalt' | 'teal' | 'emerald' | 'indigo' | 'amber' | 'steel';
  items: string[];
}

export interface LabTrack {
  title: string;
  scope: string;
  horizon: string;
  accent: 'cyan' | 'cobalt' | 'teal' | 'emerald' | 'indigo' | 'amber' | 'steel';
}

export const profile = {
  name: 'Abhay Sharma',
  shortName: 'abhay sharma',
  headline: 'Applied Physics, AI & Systems Engineer',
  location: 'Bangalore, India',
  email: 'abhaysharma77334@gmail.com',

  // Public links & availability
  github: 'https://github.com/coseye',
  linkedin: '',
  resumeUrl: '/Abhay-Sharma-Resume.pdf',
  availability:
    'Open to research roles and freelance engineering work across applied AI, computer vision, and embedded systems.',

  bio: 'Physics honours graduate (multi-stage coilgun thesis) and AI Engineer with 2+ years building hospital-pilot medical AI (fine-tuning, RAG, calibration) and ESP32-S3 wearables at Medoc Health, plus 3D dermatology vision (Edebo) at Kwasar Lab—drawn to unlocking constrained hardware, stellarator fusion optimization, and computational neuroscience.',

  experience: [
    {
      company: 'Kwasar Lab',
      location: 'Chandigarh, India',
      title: 'AI Engineer (Freelance)',
      period: 'Aug 2026 – Nov 2026',
      summary:
        'Freelance AI and computer-vision engineering with the team, focusing on 3D dermatology reconstruction and technical scoping.',
      bullets: [
        'Architected Edebo, a smartphone video-to-3D face pipeline—moving from photogrammetry to 3D Gaussian Splatting + virtual-camera remeshing and dropping redundant frame reordering for ~3-minute clinical meshes (clinic pilot).',
        'Handled recurring AI and computer-vision tasks with the team, scoping feasibility, pipelines, and evaluation.',
      ],
    },
    {
      company: 'Medoc Health',
      location: 'Chandigarh, India',
      title: 'AI Engineer',
      period: 'Apr 2025 – Aug 2026',
      summary:
        'Worked with a 5-engineer team (2 benchmarking, 2 modeling, 1 data evaluation) on system architecture, release gates, and rollout across three hospital-pilot product lines and wearable hardware.',
      bullets: [
        'Engineered Medoc Sync, a wearable camera/voice assistant for doctors—migrating from Raspberry Pi Zero 2 + Pi Camera 3 to an ESP32-S3 hybrid edge/cloud architecture and cutting latency from ~10s to ~2s.',
        'Built prescription digitization (OCR + NLP) for Medoc Sync combining handwriting OCR with doctor–patient conversation context (94% semantic similarity) and clinician correction logging, alongside lab-diagnostic classification pipelines.',
        'Worked on MedGemma 4B fine-tuning for diagnostic imaging (X-ray and ECG in hospital pilots, MRI in development) with specialist model routing (musculoskeletal abnormality at 0.894 AUROC) and idle-watchdog GPU serving keeping inference <1s.',
        'Contributed to a clinical Q&A RAG assistant over 380 medical textbooks whose re-architected ingestion cut parsing from 5 minutes to 40 seconds per book (7.5× speedup).',
        'Built evaluation harnesses and calibration release gates (ECE ≤ 0.05, triage recall ≥ 0.95) before clinical release.',
        'Designed a compact two-piece 3D-printed enclosure with sparse thermal scheduling, soldering, and assembly for manufacturing.',
      ],
    },
    {
      company: 'Medoc Health',
      location: 'Chandigarh, India',
      title: 'AI & Hardware Intern',
      period: 'Mar 2024 – Apr 2025',
      summary:
        'Designed validation protocols and bridged software computer-vision pipelines with embedded physical hardware.',
      bullets: [
        'Designed systematic testing protocols for computer vision pipelines and medical diagnostic workflows.',
        'Bridged AI models with embedded hardware and sensor peripherals across early clinical prototypes.',
      ],
    },
  ] as ExperienceRole[],

  education: {
    institution: 'Chandigarh University',
    location: 'Mohali, Punjab',
    degree: 'Bachelor of Science (Honours) in Physics',
    period: 'Aug 2021 – May 2025',
    coursework: [
      'Quantum Mechanics',
      'Statistical Physics',
      'Electromagnetism',
      'Applied Electronics',
      'Calculus',
    ],
    thesis:
      'Multi-Stage Electromagnetic Coilgun — high-voltage capacitive discharge circuitry, sequential stage timing logic, and kinetic energy transfer.',
  },

  skills: [
    {
      group: 'Programming Languages',
      accent: 'cyan',
      items: ['Python', 'C / C++ (Embedded)', 'SQL', 'Bash'],
    },
    {
      group: 'AI / ML & Vision',
      accent: 'teal',
      items: [
        'PyTorch',
        'TensorFlow',
        'OpenCV',
        'Scikit-Learn',
        'Fine-Tuning (MedGemma 4B)',
        'RAG',
        'OCR',
        'NLP',
        'Multimodal ML',
        '3D Gaussian Splatting',
        'Photogrammetry',
        '3DMM',
        'Evaluation & Calibration (ECE)',
      ],
    },
    {
      group: 'Hardware & Embedded',
      accent: 'indigo',
      items: ['ESP32-S3', 'Raspberry Pi Zero 2', 'Circuit Design', 'Soldering & Assembly', '3D Printing'],
    },
    {
      group: 'Systems & Infra',
      accent: 'steel',
      items: ['Edge AI Optimization', 'Hybrid Edge/Cloud', 'Evaluation Harnesses', 'Linux', 'Git / GitHub'],
    },
  ] satisfies SkillGroup[],

  roadmapTracks: [
    {
      title: 'Medical & Document AI',
      scope: 'Multimodal asbestos screening research, clinical scan/lab classification benchmarks, and reproducible OCR evaluation.',
      horizon: 'Active',
      accent: 'emerald',
    },
    {
      title: 'Edge AI & Self-Updating Harnesses',
      scope: 'Small/pruned models operating on constrained hardware (ESP32-S3) and benchmark-driven harnesses that adapt specialization over time.',
      horizon: 'Active',
      accent: 'teal',
    },
    {
      title: 'Physics & Stellarator Fusion',
      scope: 'Computational optimization for stellarator magnetic-confinement geometry and interactive electromagnetic coilgun simulations.',
      horizon: 'Exploring',
      accent: 'indigo',
    },
    {
      title: 'Computational Neuroscience',
      scope: 'Comparing emergent representations in brains and neural nets, neural decoding from scans/electrodes, and BCI interfaces.',
      horizon: 'Exploring',
      accent: 'amber',
    },
  ] satisfies LabTrack[],
};
