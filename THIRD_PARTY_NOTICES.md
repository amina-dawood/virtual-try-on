# Third-Party Notices

PK-VTON is an academic research/FYP repository that builds on external virtual try-on research software and pretrained model weights.

## IDM-VTON

Upstream project: https://github.com/yisol/IDM-VTON

Pretrained model: https://huggingface.co/yisol/IDM-VTON

This repository does **not** vendor or redistribute the IDM-VTON repository or pretrained weights. The notebooks clone/download upstream assets at runtime where required. Any use or redistribution of those upstream assets is governed by the upstream project/model license, not by this repository.

## Other preprocessing dependencies

The preprocessing workflow may use upstream packages/projects such as Detectron2/DensePose, OpenPose-related code, ONNX runtime components, and FASHN human parsing. Their respective licenses apply to those dependencies.

## Dataset rights

The PK-VTON team must verify rights/consent before publishing raw person images, product images, or generated images derived from them. The Git repository intentionally excludes the private/raw dataset by default.
