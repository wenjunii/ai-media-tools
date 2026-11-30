# AI Media Scout — 2026-11-30

Today's research includes 66 full guides and 32 additional screened discoveries. The guides complete 18 earlier screened records. The guides explore learned photo selection, editable word timing and captions, drawing and animation, and other creative production workflows. The metadata screening covered 130,365 retained candidate records, including 17,449 from the opening-day backlog, and the archived pages from this run. The supplemental image-to-video request returned 50 model cards. Original query results retain their recorded status. Repository queries, model tasks and primary-source supplements document the scope, source limits and coverage gaps. Unresolved quality checks remain visible on each entry.

Documentation reviewed today. Tools are not hands-on tested unless explicitly stated. Requirements and performance remain source-specific.

## Coverage

| Field | Finding |
| --- | --- |
| Images & design | Diffusers documents masked inpainting with an editable mask and a strength control. The current nobg registry response describes iterative alpha matting and foreground-color correction for compositing. Review checkpoint terms and hair-edge output separately. [Source 1](https://huggingface.co/docs/diffusers/using-diffusers/inpaint) [Source 2](https://pypi.org/pypi/nobg/json) |
| Video, animation & film | Edit-by-Track uses tracked points to carry an edit through frames. The author examples show a possible effects workflow, with camera moves and occlusions still requiring inspection. [Source 1](https://edit-by-track.github.io/) |
| Audio, music & voice | OBS documents the RNNoise option for speech noise suppression in a live filter. FFmpeg documents an arnndn route that needs a model file. Match the noise reduction route to voice, ambience and music preservation requirements. [Source 1](https://obsproject.com/kb/noise-suppression-filter) [Source 2](https://ffmpeg.org/ffmpeg-filters.html#arnndn) |
| 3D, reconstruction & assets | The TRELLIS.2 authors illustrate image-to-3D generation with textured assets. The published examples establish an asset starting point. Inspect topology, scale and material assignments before production use. [Source 1](https://microsoft.github.io/TRELLIS.2/) |
| Browser tools & web media | Transformers.js and ONNX Runtime Web document browser inference routes and execution backends. For a browser-based creative tool, check operator support and where assets and models are fetched before claiming offline use. [Source 1](https://huggingface.co/docs/transformers.js/en/index) [Source 2](https://onnxruntime.ai/docs/tutorials/web/) |
| WebXR, VR & AR | MediaPipe documents browser hand and pose landmark models. A creative WebXR scene can map those landmarks to staged gesture controls, subject to the selected camera and rendering device. [Source 1](https://developers.google.com/mediapipe/solutions/vision/hand_landmarker/web_js) [Source 2](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js) |
| Computational art & creative coding | MediaPipe documents body landmarks in a JavaScript runtime and score documents transferring tracked coordinates into a creative patch. Both provide a path for building model-driven camera sketches. [Source 1](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js) [Source 2](https://ossia.io/score-docs/processes/ai-recognition.html) |
| Interactive, immersive & live media | ossia score's ONNX guide documents passing learned pose or segmentation values into a time-based patch. A small camera-to-visual or camera-to-OSC patch is a concrete first study for an interactive work. [Source 1](https://ossia.io/realtime-ai.html) |
| 3D printing & generative CAD | FreeCAD MCP Server describes a model-mediated workflow for adding or editing FreeCAD geometry. Check object history and dimensions in FreeCAD before using any generated result in fabrication. [Source 1](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md) |
| Games & production pipelines | The Godot asset listing describes an editor assistant that can connect to Ollama. The add-on offers a game-development workflow with its own license and a separately selected model and runtime. [Source 1](https://godotengine.org/asset-library/asset/4916) |
| Motion capture & character animation | MotionMaster studies motion generation and editing from text. WHAM provides a separate route from a video clip to estimated human motion. The target character's skeleton and root motion need a separate retargeting check. [Source 1](https://openaccess.thecvf.com/content/CVPR2026/html/Jiang_MotionMaster_Generalizable_Text-Driven_Motion_Generation_and_Editing_CVPR_2026_paper.html) [Source 2](https://wham.is.tue.mpg.de/) |
| Avatars, digital humans & lip sync | LivePortrait's examples illustrate motion transfer from a driving source to a reference portrait. Inspect expression and identity stability across the shot and use reference media with suitable rights. [Source 1](https://liveportrait.github.io/) |
| VFX, compositing & relighting | Object-WIPER uses a supplied mask to guide removal of an object and associated effects in video. The author comparison is a useful way to examine shadows and other residuals when evaluating a cleanup workflow. [Source 1](https://openaccess.thecvf.com/content/CVPR2026/html/Kushwaha_Object-WIPER_Training-Free_Object_and_Associated_Effect_Removal_in_Videos_CVPR_2026_paper.html) |
| Spatial audio & volumetric media | The DCASE author proceedings describe semantic acoustic localization for a spatial listening workflow. IEM's plug-in catalogue documents Ambisonic monitoring and routing. The latter is a downstream production reference. [Source 1](https://dcase.community/workshop2026/proceedings#headingwang2026) [Source 2](https://plugins.iem.at/) |
| Photogrammetry, scanning & neural rendering | MapAnything demonstrates reconstructing scenes from images with optional camera and depth data. Refer to a published exchange format before moving a recovered point cloud or camera path into a creative application. [Source 1](https://map-anything.github.io/) [Source 2](https://colmap.github.io/format.html) |
| Editing, captions & post-production | FFmpeg documents a Whisper filter with a model path and optional subtitle output. The SubtitleMaker registry describes word-timed SRT and WebVTT exports for an editorial pass. [Source 1](https://ffmpeg.org/ffmpeg-filters.html#whisper) [Source 2](https://pypi.org/pypi/subtitlemaker/json) |
| Vector graphics, illustration & textures | StarVector's model cards document generating SVG code from an image and cite models in distinct sizes. Inspect curve structure and editability before using the generated paths in an illustration. [Source 1](https://huggingface.co/starvector/starvector-1b-im2svg) [Source 2](https://huggingface.co/starvector/starvector-8b-im2svg) |
| Typography, fonts & layout | VecGlypher predicts glyphs as editable SVG paths from descriptions or examples. The paper's generated outlines require typographic spacing and family consistency review before using them as font assets. [Source 1](https://arxiv.org/abs/2602.21461) |
| Storyboarding, narrative & comics | SillyTavern's World Info guide documents injecting matching lore entries into model context. This gives a writer a way to test recurring fictional places or characters with scoped context and backend terms. [Source 1](https://docs.sillytavern.app/usage/core-concepts/worldinfo/) |
| Creative publishing & presentation | Docling documents combining document layout understanding and optional OCR to produce structured content. Check reading order, tables and figure captions when repurposing layout-heavy source publications. [Source 1](https://docling-project.github.io/docling/) |
| Photography, restoration & color | digiKam's Labels View supports learned aesthetic scoring for album selection. The OpenEnlarge docs describe a separate repair workflow for dust in scanned negatives. Both distinguish the scope of their model-based options. [Source 1](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source 2](https://openenlarge.io/docs/zh/tools/crop-dust) |
| Data art & scientific visualization | The TensorBoard projector documentation describes inspecting learned embeddings with thumbnails and labels. Choosing a consistent image set and recording the projection settings makes the resulting exploratory artwork interpretable. [Source 1](https://www.tensorflow.org/tensorboard/tensorboard_projector_plugin) |
| Physical, robotic & kinetic installations | The current ossia score guide describes moving model detections through a patch to media or control outputs. The separate PREMIERE GitLab source returned rate-limit errors during today's checks, so its current code and license could not be reconfirmed. [Source 1](https://ossia.io/interactive-installations.html) [Source 2](https://ossia.io/realtime-ai.html) [Source 3](https://gitlab.com/ilsp-spmd-all/premiere_group/ai-toolbox/AIToolbox/-/raw/main/README.md) |
| Performance, projection & stage media | The LocalVocal author listing documents running a Whisper caption filter in OBS. The ossia score guide shows a separate visual or control route for learned pose data and time-based production. [Source 1](https://obsproject.com/forum/resources/localvocal-local-live-captions-translation-on-the-go.1769/) [Source 2](https://ossia.io/realtime-ai.html) |
| Fashion, textiles & wearable media | The SewingLDM authors document generating a structured garment pattern conditioned on text, sketches and body shape. Check the resulting dimensions, seams and fabric behavior before developing the asset. [Source 1](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) |
| Accessible media & assistive creation | LocalVocal's author documents live transcript and caption output. W3C's caption guidance provides an editorial reference for reviewing speaker changes and meaningful sound cues in the generated text. [Source 1](https://obsproject.com/forum/resources/localvocal-local-live-captions-translation-on-the-go.1769/) [Source 2](https://www.w3.org/WAI/media/av/captions/) [Source 3](https://maidr.ai/) |
| Mobile, edge & on-device creation | The Apple Core ML model card describes compiling a diffusion image synthesis pipeline for on-device deployment. Compare the documented model variants and device support before choosing one for a mobile creative application. [Source 1](https://huggingface.co/apple/coreml-stable-diffusion-2-1-base) [Source 2](https://apple.github.io/coremltools/docs-guides/source/opt-overview.html) |
| Creative learning & authoring | The Machine Learning for Kids source and learning site document training small models and using them in creative Scratch projects. A small labeled example set provides a way to inspect changes in model behavior. [Source 1](https://machinelearningforkids.co.uk/) [Source 2](https://machinelearningforkids.co.uk/#!/worksheets) |
| Archives, media restoration & collections | OCR-D and OCR4all document model-assisted recognition for historic and digitized materials. Useful preservation outputs retain page structure and a correction route for unusual type or poor scans. [Source 1](https://ocr-d.de/en/) [Source 2](https://www.ocr4all.org/) |
| Emerging & cross-disciplinary creative AI | Score's ONNX support offers a common patch for cameras, inference and control data. The Blender forge checks returned access barriers. Creative applicability still depends on the particular node and checkpoint. [Source 1](https://ossia.io/realtime-ai.html) [Source 2](https://projects.blender.org/lab/blender_mcp) |
| Neural film scan, color and reflection recovery | OpenEnlarge's Chinese documentation describes combining a trained correction model with a dust-selection mask. The bounded workflow lets a retoucher inspect the selected defects before committing corrections. [Source 1](https://openenlarge.io/docs/zh/tools/crop-dust) [Source 2](https://openenlarge.io/) |
| Machine-assisted spatial sound and surround post | Spatial Audio Dashboard turns a motion description into time-stamped positions with a local model. Its stereo preview can inform speaker placement and motion tests. A separate model dataset returned HTTP 401 during this search. [Source 1](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py) [Source 2](https://plugins.iem.at/) |
| Vector glyph synthesis and scene-text editing | The VecGlypher authors document predicting paths that can be manipulated as vector glyph outlines. Preview contours and edit the path structure before measuring how a family works across a typesetting test. [Source 1](https://arxiv.org/abs/2602.21461) |
| Semantic scene graphs and reusable 3D objects | SceneFun3D documents evaluators for functional segmentation, affordance grounding and motion. A creator can check predictions from a selected model before using them to add interactions to a scanned scene. [Source 1](https://scenefun3d.github.io/documentation/benchmarks/guidelines/) [Source 2](https://scenefun3d.github.io/documentation/license/) |
| Model-assisted rotoscoping and character animation | The One-to-All Animation and RigMo authors document, respectively, transferring a pose sequence to a character image and learning rig and motion representations. Inspect contact, proportion and exported representation for the intended animation toolchain. [Source 1](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html) [Source 2](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_RigMo_Unifying_Rig_and_Motion_Learning_for_Generative_Animation_CVPR_2026_paper.html) |
| Accessible live captions and signed media | The OBS LocalVocal listing documents local Whisper inference on a selected live audio source. Test caption delay and review names, overlaps and translation with a representative rehearsal. [Source 1](https://obsproject.com/forum/resources/localvocal-local-live-captions-translation-on-the-go.1769/) [Source 2](https://www.w3.org/WAI/media/av/captions/) |
| Node-based motion graphics and procedural handoffs | H3 Editor documents a ComfyUI timeline that builds a graph for each generated shot and receives the resulting take. The score guide shows a control-oriented patch in which learned pose coordinates drive a scene. [Source 1](https://igorls.github.io/comfyui-h3-editor/) [Source 2](https://ossia.io/score-docs/processes/ai-recognition.html) |
| Fabric, garment and sewing-pattern generation | SewingLDM provides JSON pattern output and a separate reference to GarmentCode for draping. Compare panel boundaries and stitch pairing against the intended garment before using the prediction. [Source 1](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source 2](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) |
| Model-assisted photo selection and media asset retrieval | digiKam's Image Quality Scan assigns pick labels using its downloadable aesthetic-scoring model. The tagged 9.2.0 source and KDE's stable distribution directory were checked. Review automated labels in the album before any file operations. [Source 1](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source 2](https://download.kde.org/stable/digikam/9.2.0/) [Source 3](https://invent.kde.org/graphics/digikam/-/tags) |
| Word alignment, lyric timing and translated speech for picture | Montreal Forced Aligner's acoustic-model workflow uses an existing transcript and produces timed word and phone intervals. Stable-ts documents adjusting Whisper word timestamps and writing editable subtitle files. An editor still needs to check timing against the cut. [Source 1](https://montreal-forced-aligner.readthedocs.io/en/stable/user_guide/corpus_structure.html) [Source 2](https://montreal-forced-aligner.readthedocs.io/en/stable/user_guide/workflows/alignment.html) [Source 3](https://pypi.org/pypi/stable-ts/json) |

## Search and review counts

40 creative fields; 268/268 repository queries attempted; 21/21 model-task queries attempted. 21351 distinct source candidates and 978 model leads. 66 detailed profiles and 32 additional screened discoveries. Source gaps: 0 failed repository queries, 0 partial repository queries, 99 bounded repository queries, 1 failed model-task queries and 1 web ecosystem gaps. Raw search candidates include duplicates of known tools, excluded projects and projects awaiting review; they are not verified recommendations.

## Research beyond GitHub

- **gitlab** · searched: GitLab.com returned HTTP 429 for targeted topic and performance-tool repository checks. KDE’s GitLab instance supplied a new digiKam source tag and the complete tagged software grant for its learned photo-selection workflow. [Source](https://invent.kde.org/graphics/digikam/-/tags) [Source](https://invent.kde.org/graphics/digikam/-/raw/v9.2.0/LICENSES/GPL-2.0-or-later.txt) [Source](https://gitlab.com/explore/projects/topics/whisper)
- **codeberg** · gap: Search-index access was blocked. The public repository searches for Whisper transcription and SDXL image generation returned an access interstitial, leaving current creative and license evidence unresolved.
- **sourcehut** · searched: The project directory surfaced WhisperUI, an older Rust front end for Whisper, and a Diffuser project. Repository trees returned access errors and the tested WhisperUI license path was unavailable. No entry was added from these findings. [Source](https://sr.ht/projects?search=whisper) [Source](https://sr.ht/projects?search=diffusion) [Source](https://sr.ht/~tmayoff/WhisperUI/) [Source](https://sr.ht/~rockerboo/diffuser/)
- **packages** · searched: Publisher registry data supplied new or retained references for SubtitleMaker, stable-ts, DeepFilterNet and nobg. PyPI storefront interstitials and the npm storefront denial limited some routes. The package API responses and actual project licenses remained separate checks. [Source](https://pypi.org/pypi/subtitlemaker/json) [Source](https://pypi.org/pypi/stable-ts/json) [Source](https://pypi.org/pypi/deepfilternet/json) [Source](https://registry.npmjs.org/@huggingface%2ftransformers/latest)
- **creative-plugins** · searched: The OBS host listing confirms the LocalVocal author’s caption plug-in. The Godot listing and ComfyUI registry provided editor and node ecosystem references. Host packages and model terms need independent checks. [Source](https://obsproject.com/forum/resources/localvocal-local-live-captions-translation-on-the-go.1769/) [Source](https://godotengine.org/asset-library/asset/4916) [Source](https://registry.comfy.org/nodes/nobg)
- **project-sites** · searched: Project manuals covered digiKam photo selection, Montreal Forced Aligner dialogue timing and score’s model-to-graphics routing. These sources document creative workflows and concrete dependencies. [Source](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source](https://montreal-forced-aligner.readthedocs.io/en/stable/user_guide/workflows/alignment.html) [Source](https://ossia.io/realtime-ai.html)
- **research-code** · searched: The StarVector and SewingLDM authors supplied papers, released source and runnable workflow documentation. SceneFun3D’s author guidelines documented the evaluation tasks and distinct dataset terms. [Source](https://starvector.github.io/) [Source](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source](https://scenefun3d.github.io/documentation/benchmarks/guidelines/)
- **international** · searched: Read OpenEnlarge’s Chinese repair documentation and the Japanese OpenCaptions project site. The Spanish digiKam manual page was accessible and included untranslated sections for learned scoring. Model and supply terms remain source-specific. [Source](https://openenlarge.io/docs/zh/tools/crop-dust) [Source](https://opencaptions.app/ja/) [Source](https://docs.digikam.org/es/left_sidebar/labels_view.html)

## Collection limitations

- images: bounded or incomplete query: topic:diffusion pushed:>=2026-10-31 is:public fork:false archived:false (200 of 259 matches sampled)
- images: bounded or incomplete query: topic:diffusion is:public fork:false archived:false (200 of 1580 matches sampled)
- images: bounded or incomplete query: AI image generation pushed:>=2026-10-31 is:public fork:false archived:false (400 of 1691 matches sampled)
- images: bounded or incomplete query: AI image generation created:>=2026-10-31 is:public fork:false archived:false (200 of 804 matches sampled)
- images: bounded or incomplete query: AI image generation is:public fork:false archived:false (300 of 16745 matches sampled)
- video: bounded or incomplete query: AI video pushed:>=2026-10-31 is:public fork:false archived:false (200 of 18492 matches sampled)
- video: bounded or incomplete query: AI video created:>=2026-10-31 is:public fork:false archived:false (300 of 12518 matches sampled)
- video: bounded or incomplete query: AI video is:public fork:false archived:false (200 of 103632 matches sampled)
- video: bounded or incomplete query: topic:video-generation pushed:>=2026-10-31 is:public fork:false archived:false (200 of 2384 matches sampled)
- video: bounded or incomplete query: topic:video-generation created:>=2026-10-31 is:public fork:false archived:false (200 of 1057 matches sampled)
- video: bounded or incomplete query: topic:video-generation is:public fork:false archived:false (200 of 6022 matches sampled)
- audio: bounded or incomplete query: topic:music-generation pushed:>=2026-10-31 is:public fork:false archived:false (300 of 412 matches sampled)
- audio: bounded or incomplete query: topic:music-generation is:public fork:false archived:false (200 of 1532 matches sampled)
- audio: bounded or incomplete query: AI audio pushed:>=2026-10-31 is:public fork:false archived:false (200 of 4476 matches sampled)
- audio: bounded or incomplete query: AI audio created:>=2026-10-31 is:public fork:false archived:false (200 of 2407 matches sampled)
- audio: bounded or incomplete query: AI audio is:public fork:false archived:false (200 of 31882 matches sampled)
- 3d: bounded or incomplete query: 3D generation pushed:>=2026-10-31 is:public fork:false archived:false (200 of 708 matches sampled)
- 3d: bounded or incomplete query: 3D generation created:>=2026-10-31 is:public fork:false archived:false (200 of 373 matches sampled)
- 3d: bounded or incomplete query: 3D generation is:public fork:false archived:false (200 of 6385 matches sampled)
- 3d: bounded or incomplete query: topic:3d-reconstruction pushed:>=2026-10-31 is:public fork:false archived:false (200 of 350 matches sampled)
- 3d: bounded or incomplete query: topic:3d-reconstruction is:public fork:false archived:false (200 of 2254 matches sampled)
- web: bounded or incomplete query: topic:webgpu pushed:>=2026-10-31 is:public fork:false archived:false (200 of 1572 matches sampled)
- web: bounded or incomplete query: topic:webgpu created:>=2026-10-31 is:public fork:false archived:false (200 of 559 matches sampled)
- web: bounded or incomplete query: topic:webgpu is:public fork:false archived:false (200 of 4179 matches sampled)
- xr: bounded or incomplete query: AI WebXR is:public fork:false archived:false (199 of 219 matches sampled)
- xr: bounded or incomplete query: AI VR pushed:>=2026-10-31 is:public fork:false archived:false (200 of 436 matches sampled)
- xr: bounded or incomplete query: AI VR created:>=2026-10-31 is:public fork:false archived:false (200 of 247 matches sampled)
- xr: bounded or incomplete query: AI VR is:public fork:false archived:false (200 of 3261 matches sampled)
- computational: bounded or incomplete query: AI creative coding is:public fork:false archived:false (200 of 1078 matches sampled)
- computational: bounded or incomplete query: topic:generative-art pushed:>=2026-10-31 is:public fork:false archived:false (200 of 1344 matches sampled)
- computational: bounded or incomplete query: topic:generative-art created:>=2026-10-31 is:public fork:false archived:false (200 of 685 matches sampled)
- computational: bounded or incomplete query: topic:generative-art is:public fork:false archived:false (200 of 5157 matches sampled)
- interactive: bounded or incomplete query: AI interactive art is:public fork:false archived:false (200 of 751 matches sampled)
- fabrication: bounded or incomplete query: AI CAD pushed:>=2026-10-31 is:public fork:false archived:false (200 of 1010 matches sampled)
- fabrication: bounded or incomplete query: AI CAD created:>=2026-10-31 is:public fork:false archived:false (200 of 516 matches sampled)
- fabrication: bounded or incomplete query: AI CAD is:public fork:false archived:false (200 of 4014 matches sampled)
- fabrication: bounded or incomplete query: AI 3D printing is:public fork:false archived:false (200 of 425 matches sampled)
- gaming: bounded or incomplete query: AI game assets pushed:>=2026-10-31 is:public fork:false archived:false (200 of 218 matches sampled)
- gaming: bounded or incomplete query: AI game assets is:public fork:false archived:false (200 of 845 matches sampled)
- gaming: bounded or incomplete query: AI blender pushed:>=2026-10-31 is:public fork:false archived:false (200 of 776 matches sampled)
- gaming: bounded or incomplete query: AI blender created:>=2026-10-31 is:public fork:false archived:false (200 of 530 matches sampled)
- gaming: bounded or incomplete query: AI blender is:public fork:false archived:false (200 of 2386 matches sampled)
- motion: bounded or incomplete query: AI motion capture is:public fork:false archived:false (200 of 273 matches sampled)
- motion: bounded or incomplete query: motion generation pushed:>=2026-10-31 is:public fork:false archived:false (200 of 216 matches sampled)
- motion: bounded or incomplete query: motion generation is:public fork:false archived:false (200 of 1700 matches sampled)
- avatars: bounded or incomplete query: AI avatar pushed:>=2026-10-31 is:public fork:false archived:false (200 of 837 matches sampled)
- avatars: bounded or incomplete query: AI avatar created:>=2026-10-31 is:public fork:false archived:false (200 of 457 matches sampled)
- avatars: bounded or incomplete query: AI avatar is:public fork:false archived:false (200 of 6665 matches sampled)
- avatars: bounded or incomplete query: lip sync pushed:>=2026-10-31 is:public fork:false archived:false (200 of 467 matches sampled)
- avatars: bounded or incomplete query: lip sync created:>=2026-10-31 is:public fork:false archived:false (200 of 299 matches sampled)
- avatars: bounded or incomplete query: lip sync is:public fork:false archived:false (200 of 2887 matches sampled)
- vfx: bounded or incomplete query: AI visual effects is:public fork:false archived:false (200 of 471 matches sampled)
- capture: bounded or incomplete query: topic:gaussian-splatting pushed:>=2026-10-31 is:public fork:false archived:false (200 of 369 matches sampled)
- capture: bounded or incomplete query: topic:gaussian-splatting is:public fork:false archived:false (400 of 1258 matches sampled)
- capture: bounded or incomplete query: neural reconstruction is:public fork:false archived:false (200 of 1405 matches sampled)
- editing: bounded or incomplete query: AI video editing pushed:>=2026-10-31 is:public fork:false archived:false (200 of 1470 matches sampled)
- editing: bounded or incomplete query: AI video editing created:>=2026-10-31 is:public fork:false archived:false (200 of 1005 matches sampled)
- editing: bounded or incomplete query: AI video editing is:public fork:false archived:false (200 of 5020 matches sampled)
- editing: bounded or incomplete query: AI subtitle pushed:>=2026-10-31 is:public fork:false archived:false (200 of 517 matches sampled)
- editing: bounded or incomplete query: AI subtitle created:>=2026-10-31 is:public fork:false archived:false (200 of 278 matches sampled)
- editing: bounded or incomplete query: AI subtitle is:public fork:false archived:false (200 of 2661 matches sampled)
- vector: bounded or incomplete query: AI SVG pushed:>=2026-10-31 is:public fork:false archived:false (200 of 811 matches sampled)
- vector: bounded or incomplete query: AI SVG created:>=2026-10-31 is:public fork:false archived:false (200 of 493 matches sampled)
- vector: bounded or incomplete query: AI SVG is:public fork:false archived:false (200 of 2586 matches sampled)
- typography: bounded or incomplete query: AI typography pushed:>=2026-10-31 is:public fork:false archived:false (200 of 235 matches sampled)
- typography: bounded or incomplete query: AI typography is:public fork:false archived:false (200 of 894 matches sampled)
- typography: bounded or incomplete query: font generation is:public fork:false archived:false (200 of 438 matches sampled)
- storytelling: bounded or incomplete query: AI storyboard pushed:>=2026-10-31 is:public fork:false archived:false (200 of 589 matches sampled)
- storytelling: bounded or incomplete query: AI storyboard created:>=2026-10-31 is:public fork:false archived:false (200 of 364 matches sampled)
- storytelling: bounded or incomplete query: AI storyboard is:public fork:false archived:false (200 of 2333 matches sampled)
- storytelling: bounded or incomplete query: AI comic pushed:>=2026-10-31 is:public fork:false archived:false (200 of 297 matches sampled)
- storytelling: bounded or incomplete query: AI comic is:public fork:false archived:false (200 of 3354 matches sampled)
- publishing: bounded or incomplete query: AI presentation pushed:>=2026-10-31 is:public fork:false archived:false (200 of 1175 matches sampled)
- publishing: bounded or incomplete query: AI presentation created:>=2026-10-31 is:public fork:false archived:false (200 of 707 matches sampled)
- publishing: bounded or incomplete query: AI presentation is:public fork:false archived:false (200 of 9625 matches sampled)
- publishing: bounded or incomplete query: AI publishing pushed:>=2026-10-31 is:public fork:false archived:false (200 of 1038 matches sampled)
- publishing: bounded or incomplete query: AI publishing created:>=2026-10-31 is:public fork:false archived:false (200 of 493 matches sampled)
- publishing: bounded or incomplete query: AI publishing is:public fork:false archived:false (200 of 4839 matches sampled)
- photography: bounded or incomplete query: AI photo restoration is:public fork:false archived:false (200 of 233 matches sampled)
- photography: bounded or incomplete query: AI colorization pushed:>=2026-10-31 is:public fork:false archived:false (200 of 518 matches sampled)
- photography: bounded or incomplete query: AI colorization created:>=2026-10-31 is:public fork:false archived:false (200 of 319 matches sampled)
- photography: bounded or incomplete query: AI colorization is:public fork:false archived:false (200 of 5248 matches sampled)
- visualization: bounded or incomplete query: AI visualization pushed:>=2026-10-31 is:public fork:false archived:false (200 of 3034 matches sampled)
- visualization: bounded or incomplete query: AI visualization created:>=2026-10-31 is:public fork:false archived:false (200 of 1717 matches sampled)
- visualization: bounded or incomplete query: AI visualization is:public fork:false archived:false (200 of 40839 matches sampled)
- visualization: bounded or incomplete query: AI data art is:public fork:false archived:false (200 of 1086 matches sampled)
- performance: bounded or incomplete query: AI live visuals is:public fork:false archived:false (200 of 874 matches sampled)
- fashion: bounded or incomplete query: AI fashion design is:public fork:false archived:false (200 of 689 matches sampled)
- fashion: bounded or incomplete query: AI textile is:public fork:false archived:false (200 of 571 matches sampled)
- accessibility: bounded or incomplete query: AI audio description is:public fork:false archived:false (200 of 286 matches sampled)
- mobile: bounded or incomplete query: AI mobile media is:public fork:false archived:false (200 of 243 matches sampled)
- education: bounded or incomplete query: AI explainer pushed:>=2026-10-31 is:public fork:false archived:false (200 of 7046 matches sampled)
- education: bounded or incomplete query: AI explainer created:>=2026-10-31 is:public fork:false archived:false (200 of 4745 matches sampled)
- education: bounded or incomplete query: AI explainer is:public fork:false archived:false (200 of 45600 matches sampled)
- frontier: bounded or incomplete query: AI creative tools pushed:>=2026-10-31 is:public fork:false archived:false (200 of 305 matches sampled)
- frontier: bounded or incomplete query: AI creative tools is:public fork:false archived:false (200 of 2236 matches sampled)
- frontier: bounded or incomplete query: AI digital art is:public fork:false archived:false (200 of 789 matches sampled)
- frontier: bounded or incomplete query: AI multimedia is:public fork:false archived:false (200 of 1270 matches sampled)
- frontier: bounded or incomplete query: AI new media is:public fork:false archived:false (200 of 543 matches sampled)
- Watchlist blendergpt3d/blender-ai-addon: HTTP 404 from api.github.com/repos/blendergpt3d/blender-ai-addon; source not collected
- Watchlist xy952193312-creator/ai-studio-cep: HTTP 404 from api.github.com/repos/xy952193312-creator/ai-studio-cep; source not collected
- Watchlist sealeee/spritekiln: HTTP 404 from api.github.com/repos/sealeee/spritekiln; source not collected
- Watchlist tdi-true-digital-intelligence/t.d.i-labs-realestate-edit: HTTP 404 from api.github.com/repos/tdi-true-digital-intelligence/t.d.i-labs-realestate-edit; source not collected
- Watchlist sytesims/imagination-is-all-you-need: HTTP 404 from api.github.com/repos/sytesims/imagination-is-all-you-need; source not collected
- Watchlist nfekete82/mlx-nobby: HTTP 404 from api.github.com/repos/nfekete82/mlx-nobby; source not collected
- Watchlist alexadams6ix/imagera-skills: HTTP 404 from api.github.com/repos/alexadams6ix/imagera-skills; source not collected
- Watchlist lsy2266/image-workbench: HTTP 404 from api.github.com/repos/lsy2266/image-workbench; source not collected
- Watchlist wiroai/n8n-nodes-wiroai: HTTP 404 from api.github.com/repos/wiroai/n8n-nodes-wiroai; source not collected
- Watchlist yueguang2/chenyu-bridge: HTTP 404 from api.github.com/repos/yueguang2/chenyu-bridge; source not collected
- Watchlist diegochagas/gimphoto-ai: HTTP 404 from api.github.com/repos/diegochagas/gimphoto-ai; source not collected
- Watchlist gxwemedia/comfyui_gxnodes: HTTP 404 from api.github.com/repos/gxwemedia/comfyui_gxnodes; source not collected
- Watchlist reiarthur/photo-restorer: HTTP 404 from api.github.com/repos/reiarthur/photo-restorer; source not collected
- Watchlist wdfewwdev-web/tileweaver: HTTP 404 from api.github.com/repos/wdfewwdev-web/tileweaver; source not collected
- Watchlist jesserobbins/photo-restore: HTTP 404 from api.github.com/repos/jesserobbins/photo-restore; source not collected
- Watchlist rayanechch-dev/kiln-plugin-blender: HTTP 404 from api.github.com/repos/rayanechch-dev/kiln-plugin-blender; source not collected
- Watchlist pannagaja/retypo: HTTP 404 from api.github.com/repos/pannagaja/retypo; source not collected
- Watchlist davidtelles/ai-video-studio: HTTP 404 from api.github.com/repos/davidtelles/ai-video-studio; source not collected
- Watchlist klphp/svg-studio: HTTP 404 from api.github.com/repos/klphp/svg-studio; source not collected
- Watchlist gtwatts/ferrocut: HTTP 404 from api.github.com/repos/gtwatts/ferrocut; source not collected
- Watchlist justynberk/reel-kit: HTTP 404 from api.github.com/repos/justynberk/reel-kit; source not collected
- Watchlist ali-maruf/auteur: HTTP 404 from api.github.com/repos/ali-maruf/auteur; source not collected
- Watchlist amg555/frameforge: HTTP 404 from api.github.com/repos/amg555/frameforge; source not collected
- Watchlist sytesims/imagination-is-all-you-need: HTTP 404 from api.github.com/repos/sytesims/imagination-is-all-you-need; source not collected (earlier attempt in this observation)
- Watchlist nfekete82/mlx-nobby: HTTP 404 from api.github.com/repos/nfekete82/mlx-nobby; source not collected (earlier attempt in this observation)
- Watchlist alexadams6ix/imagera-skills: HTTP 404 from api.github.com/repos/alexadams6ix/imagera-skills; source not collected (earlier attempt in this observation)
- Watchlist yqyq-ai/takecheck: HTTP 404 from api.github.com/repos/yqyq-ai/takecheck; source not collected
- Watchlist wiroai/n8n-nodes-wiroai: HTTP 404 from api.github.com/repos/wiroai/n8n-nodes-wiroai; source not collected (earlier attempt in this observation)
- Watchlist gsstharun/the-youtube-automation-agent: HTTP 404 from api.github.com/repos/gsstharun/the-youtube-automation-agent; source not collected
- Watchlist jamieatgit/videopipeline: HTTP 404 from api.github.com/repos/jamieatgit/videopipeline; source not collected
- Watchlist gallowforge/filmforge: HTTP 404 from api.github.com/repos/gallowforge/filmforge; source not collected
- Watchlist yueguang2/chenyu-bridge: HTTP 404 from api.github.com/repos/yueguang2/chenyu-bridge; source not collected (earlier attempt in this observation)
- Watchlist upendrx/ai-video-editing-agent: HTTP 404 from api.github.com/repos/upendrx/ai-video-editing-agent; source not collected
- Watchlist gxwemedia/comfyui_gxnodes: HTTP 404 from api.github.com/repos/gxwemedia/comfyui_gxnodes; source not collected (earlier attempt in this observation)
- Watchlist abolfazlhesami88/abm: HTTP 404 from api.github.com/repos/abolfazlhesami88/abm; source not collected
- Watchlist ludovic111/kimchi: HTTP 404 from api.github.com/repos/ludovic111/kimchi; source not collected
- Watchlist blixvip/easyedit: HTTP 404 from api.github.com/repos/blixvip/easyedit; source not collected
- Watchlist blixvip/html-anime: HTTP 404 from api.github.com/repos/blixvip/html-anime; source not collected
- Watchlist voughtboysjj-rgb/ai-subtitle-generator: HTTP 404 from api.github.com/repos/voughtboysjj-rgb/ai-subtitle-generator; source not collected
- Watchlist bsmediavn/studio-agent: HTTP 404 from api.github.com/repos/bsmediavn/studio-agent; source not collected
- Watchlist open-montage-app/openmontage: HTTP 404 from api.github.com/repos/open-montage-app/openmontage; source not collected
- Watchlist bigeye0x0/bigeye-sticker-video: HTTP 404 from api.github.com/repos/bigeye0x0/bigeye-sticker-video; source not collected
- Watchlist kwebby/cutscript: HTTP 404 from api.github.com/repos/kwebby/cutscript; source not collected
- Watchlist megatih/subgenplayer: HTTP 404 from api.github.com/repos/megatih/subgenplayer; source not collected
- Watchlist vocnu/engine: HTTP 404 from api.github.com/repos/vocnu/engine; source not collected
- Watchlist sandalkuilang/dalang: HTTP 404 from api.github.com/repos/sandalkuilang/dalang; source not collected
- Watchlist sayamdev/context-desk: HTTP 404 from api.github.com/repos/sayamdev/context-desk; source not collected
- Watchlist jianjianai/animaquill: HTTP 404 from api.github.com/repos/jianjianai/animaquill; source not collected
- Watchlist davidtelles/ai-video-studio: HTTP 404 from api.github.com/repos/davidtelles/ai-video-studio; source not collected (earlier attempt in this observation)
- Watchlist blixvip/blendclone: HTTP 404 from api.github.com/repos/blixvip/blendclone; source not collected
- Watchlist edwardaiwang-svg/kinodraw: HTTP 404 from api.github.com/repos/edwardaiwang-svg/kinodraw; source not collected
- Watchlist oliverzdev/emile: HTTP 404 from api.github.com/repos/oliverzdev/emile; source not collected
- Watchlist rasashift/subtitle-craft: HTTP 404 from api.github.com/repos/rasashift/subtitle-craft; source not collected
- Watchlist openvalle/valle: HTTP 404 from api.github.com/repos/openvalle/valle; source not collected
- Watchlist revlinehq/revline: HTTP 404 from api.github.com/repos/revlinehq/revline; source not collected
- Watchlist sfx-tech/local-transcriber: HTTP 404 from api.github.com/repos/sfx-tech/local-transcriber; source not collected
- Watchlist reaperxd67/atlasforge-ai: HTTP 404 from api.github.com/repos/reaperxd67/atlasforge-ai; source not collected
- Watchlist emirhan2221/omni-describer: HTTP 404 from api.github.com/repos/emirhan2221/omni-describer; source not collected
- Watchlist aaronstanley78/ffmpeg-forge-cli: HTTP 404 from api.github.com/repos/aaronstanley78/ffmpeg-forge-cli; source not collected
- Watchlist backblaze-b2-samples/ai-video-dubbing-voice-clone-lip-sync: HTTP 404 from api.github.com/repos/backblaze-b2-samples/ai-video-dubbing-voice-clone-lip-sync; source not collected
- Watchlist amitbaz/music-production-ai-mentor: HTTP 404 from api.github.com/repos/amitbaz/music-production-ai-mentor; source not collected
- Watchlist calemediadev/cale-ai-workbench: HTTP 404 from api.github.com/repos/calemediadev/cale-ai-workbench; source not collected
- Watchlist amg555/frameforge: HTTP 404 from api.github.com/repos/amg555/frameforge; source not collected (earlier attempt in this observation)
- Watchlist sytesims/imagination-is-all-you-need: HTTP 404 from api.github.com/repos/sytesims/imagination-is-all-you-need; source not collected (earlier attempt in this observation)
- Watchlist nfekete82/mlx-nobby: HTTP 404 from api.github.com/repos/nfekete82/mlx-nobby; source not collected (earlier attempt in this observation)
- Watchlist motazjamil/sada-ivoice: HTTP 404 from api.github.com/repos/motazjamil/sada-ivoice; source not collected
- Watchlist alexadams6ix/imagera-skills: HTTP 404 from api.github.com/repos/alexadams6ix/imagera-skills; source not collected (earlier attempt in this observation)
- Watchlist wiroai/n8n-nodes-wiroai: HTTP 404 from api.github.com/repos/wiroai/n8n-nodes-wiroai; source not collected (earlier attempt in this observation)
- Watchlist abolfazlhesami88/abm: HTTP 404 from api.github.com/repos/abolfazlhesami88/abm; source not collected (earlier attempt in this observation)
- Watchlist blixvip/easyedit: HTTP 404 from api.github.com/repos/blixvip/easyedit; source not collected (earlier attempt in this observation)
- Watchlist bsmediavn/studio-agent: HTTP 404 from api.github.com/repos/bsmediavn/studio-agent; source not collected (earlier attempt in this observation)
- Watchlist barnine/barnine: HTTP 404 from api.github.com/repos/barnine/barnine; source not collected
- Watchlist tcpipuk/snac-go: HTTP 404 from api.github.com/repos/tcpipuk/snac-go; source not collected
- Watchlist vocnu/engine: HTTP 404 from api.github.com/repos/vocnu/engine; source not collected (earlier attempt in this observation)
- Watchlist agent9ether/vybe-studio-desktop: HTTP 404 from api.github.com/repos/agent9ether/vybe-studio-desktop; source not collected
- Watchlist rajbhx/deepdenoiser-max: HTTP 404 from api.github.com/repos/rajbhx/deepdenoiser-max; source not collected
- Watchlist jrspkmi-ai/scriberelay: HTTP 404 from api.github.com/repos/jrspkmi-ai/scriberelay; source not collected
- Watchlist davidtelles/ai-video-studio: HTTP 404 from api.github.com/repos/davidtelles/ai-video-studio; source not collected (earlier attempt in this observation)
- Watchlist namiduharshana/minutecanvas: HTTP 404 from api.github.com/repos/namiduharshana/minutecanvas; source not collected
- Watchlist oliverzdev/emile: HTTP 404 from api.github.com/repos/oliverzdev/emile; source not collected (earlier attempt in this observation)
- Watchlist vloom-audio/vloomdaw: HTTP 404 from api.github.com/repos/vloom-audio/vloomdaw; source not collected
- Watchlist sfx-tech/local-transcriber: HTTP 404 from api.github.com/repos/sfx-tech/local-transcriber; source not collected (earlier attempt in this observation)
- Watchlist reaperxd67/atlasforge-ai: HTTP 404 from api.github.com/repos/reaperxd67/atlasforge-ai; source not collected (earlier attempt in this observation)
- Watchlist blendergpt3d/blender-ai-addon: HTTP 404 from api.github.com/repos/blendergpt3d/blender-ai-addon; source not collected (earlier attempt in this observation)
- Watchlist greentheo/caliper: HTTP 404 from api.github.com/repos/greentheo/caliper; source not collected
- Watchlist sytesims/imagination-is-all-you-need: HTTP 404 from api.github.com/repos/sytesims/imagination-is-all-you-need; source not collected (earlier attempt in this observation)
- Watchlist wiroai/n8n-nodes-wiroai: HTTP 404 from api.github.com/repos/wiroai/n8n-nodes-wiroai; source not collected (earlier attempt in this observation)
- Watchlist kralik43/fea-studio: HTTP 404 from api.github.com/repos/kralik43/fea-studio; source not collected
- Watchlist abolfazlhesami88/abm: HTTP 404 from api.github.com/repos/abolfazlhesami88/abm; source not collected (earlier attempt in this observation)
- Watchlist licincan/blender-ai-mcp-addon: HTTP 404 from api.github.com/repos/licincan/blender-ai-mcp-addon; source not collected
- Watchlist hitkeeen/blender-ai-addon: HTTP 404 from api.github.com/repos/hitkeeen/blender-ai-addon; source not collected
- Watchlist qervas/ohao_engine: HTTP 404 from api.github.com/repos/qervas/ohao_engine; source not collected
- Watchlist rayanechch-dev/kiln-plugin-blender: HTTP 404 from api.github.com/repos/rayanechch-dev/kiln-plugin-blender; source not collected (earlier attempt in this observation)
- Watchlist makofisch/kiln: HTTP 404 from api.github.com/repos/makofisch/kiln; source not collected
- Watchlist jianjianai/animaquill: HTTP 404 from api.github.com/repos/jianjianai/animaquill; source not collected (earlier attempt in this observation)
- Watchlist d-onworks/free-sketch: HTTP 404 from api.github.com/repos/d-onworks/free-sketch; source not collected
- Watchlist blixvip/blendclone: HTTP 404 from api.github.com/repos/blixvip/blendclone; source not collected (earlier attempt in this observation)
- Watchlist bit-spirit/unmesh: HTTP 404 from api.github.com/repos/bit-spirit/unmesh; source not collected
- Watchlist xy952193312-creator/ai-studio-cep: HTTP 404 from api.github.com/repos/xy952193312-creator/ai-studio-cep; source not collected (earlier attempt in this observation)
- Watchlist ali-maruf/auteur: HTTP 404 from api.github.com/repos/ali-maruf/auteur; source not collected (earlier attempt in this observation)
- Watchlist nordup/askaboard: HTTP 404 from api.github.com/repos/nordup/askaboard; source not collected
- Watchlist lsy2266/image-workbench: HTTP 404 from api.github.com/repos/lsy2266/image-workbench; source not collected (earlier attempt in this observation)
- Watchlist in-piyush/immersive-web-design: HTTP 404 from api.github.com/repos/in-piyush/immersive-web-design; source not collected
- Watchlist tju-tomorrow/lingrui-cavanote: HTTP 404 from api.github.com/repos/tju-tomorrow/lingrui-cavanote; source not collected
- Watchlist blixvip/html-anime: HTTP 404 from api.github.com/repos/blixvip/html-anime; source not collected (earlier attempt in this observation)
- Watchlist pannagaja/retypo: HTTP 404 from api.github.com/repos/pannagaja/retypo; source not collected (earlier attempt in this observation)
- Watchlist klphp/svg-studio: HTTP 404 from api.github.com/repos/klphp/svg-studio; source not collected (earlier attempt in this observation)
- Watchlist in-piyush/immersive-web-design: HTTP 404 from api.github.com/repos/in-piyush/immersive-web-design; source not collected (earlier attempt in this observation)
- Watchlist nfekete82/mlx-nobby: HTTP 404 from api.github.com/repos/nfekete82/mlx-nobby; source not collected (earlier attempt in this observation)
- Watchlist yueguang2/chenyu-bridge: HTTP 404 from api.github.com/repos/yueguang2/chenyu-bridge; source not collected (earlier attempt in this observation)
- Watchlist wdfewwdev-web/tileweaver: HTTP 404 from api.github.com/repos/wdfewwdev-web/tileweaver; source not collected (earlier attempt in this observation)
- Watchlist openvalle/valle: HTTP 404 from api.github.com/repos/openvalle/valle; source not collected (earlier attempt in this observation)
- Watchlist nordup/askaboard: HTTP 404 from api.github.com/repos/nordup/askaboard; source not collected (earlier attempt in this observation)
- Watchlist tju-tomorrow/lingrui-cavanote: HTTP 404 from api.github.com/repos/tju-tomorrow/lingrui-cavanote; source not collected (earlier attempt in this observation)
- Watchlist hitkeeen/blender-ai-addon: HTTP 404 from api.github.com/repos/hitkeeen/blender-ai-addon; source not collected (earlier attempt in this observation)
- Watchlist devjay4561/flowpaper: HTTP 404 from api.github.com/repos/devjay4561/flowpaper; source not collected
- Watchlist namiduharshana/minutecanvas: HTTP 404 from api.github.com/repos/namiduharshana/minutecanvas; source not collected (earlier attempt in this observation)
- Watchlist damell01/stitchstudio_desktop: HTTP 404 from api.github.com/repos/damell01/stitchstudio_desktop; source not collected
- Watchlist calemediadev/cale-ai-workbench: HTTP 404 from api.github.com/repos/calemediadev/cale-ai-workbench; source not collected (earlier attempt in this observation)
- Watchlist greentheo/caliper: HTTP 404 from api.github.com/repos/greentheo/caliper; source not collected (earlier attempt in this observation)
- Watchlist kralik43/fea-studio: HTTP 404 from api.github.com/repos/kralik43/fea-studio; source not collected (earlier attempt in this observation)
- Watchlist d-onworks/free-sketch: HTTP 404 from api.github.com/repos/d-onworks/free-sketch; source not collected (earlier attempt in this observation)
- Watchlist bit-spirit/unmesh: HTTP 404 from api.github.com/repos/bit-spirit/unmesh; source not collected (earlier attempt in this observation)
- Watchlist damell01/stitchstudio_desktop: HTTP 404 from api.github.com/repos/damell01/stitchstudio_desktop; source not collected (earlier attempt in this observation)
- Watchlist blendergpt3d/blender-ai-addon: HTTP 404 from api.github.com/repos/blendergpt3d/blender-ai-addon; source not collected (earlier attempt in this observation)
- Watchlist sealeee/spritekiln: HTTP 404 from api.github.com/repos/sealeee/spritekiln; source not collected (earlier attempt in this observation)
- Watchlist calemediadev/cale-ai-workbench: HTTP 404 from api.github.com/repos/calemediadev/cale-ai-workbench; source not collected (earlier attempt in this observation)
- Watchlist syuaibsyuaib/ssyubix-pixelart-mcp: HTTP 404 from api.github.com/repos/syuaibsyuaib/ssyubix-pixelart-mcp; source not collected
- Watchlist licincan/blender-ai-mcp-addon: HTTP 404 from api.github.com/repos/licincan/blender-ai-mcp-addon; source not collected (earlier attempt in this observation)
- Watchlist hitkeeen/blender-ai-addon: HTTP 404 from api.github.com/repos/hitkeeen/blender-ai-addon; source not collected (earlier attempt in this observation)
- Watchlist makofisch/kiln: HTTP 404 from api.github.com/repos/makofisch/kiln; source not collected (earlier attempt in this observation)
- Watchlist amg555/frameforge: HTTP 404 from api.github.com/repos/amg555/frameforge; source not collected (earlier attempt in this observation)
- Watchlist in-piyush/immersive-web-design: HTTP 404 from api.github.com/repos/in-piyush/immersive-web-design; source not collected (earlier attempt in this observation)
- Watchlist abolfazlhesami88/abm: HTTP 404 from api.github.com/repos/abolfazlhesami88/abm; source not collected (earlier attempt in this observation)
- Watchlist hyperkidxp/hadi-got-motion: HTTP 404 from api.github.com/repos/hyperkidxp/hadi-got-motion; source not collected
- Watchlist sandalkuilang/dalang: HTTP 404 from api.github.com/repos/sandalkuilang/dalang; source not collected (earlier attempt in this observation)
- Watchlist rayanechch-dev/kiln-plugin-blender: HTTP 404 from api.github.com/repos/rayanechch-dev/kiln-plugin-blender; source not collected (earlier attempt in this observation)
- Watchlist jianjianai/animaquill: HTTP 404 from api.github.com/repos/jianjianai/animaquill; source not collected (earlier attempt in this observation)
- Watchlist oliverzdev/emile: HTTP 404 from api.github.com/repos/oliverzdev/emile; source not collected (earlier attempt in this observation)
- Watchlist openvalle/valle: HTTP 404 from api.github.com/repos/openvalle/valle; source not collected (earlier attempt in this observation)
- Watchlist bsmediavn/studio-agent: HTTP 404 from api.github.com/repos/bsmediavn/studio-agent; source not collected (earlier attempt in this observation)
- Watchlist ludovic111/kimchi: HTTP 404 from api.github.com/repos/ludovic111/kimchi; source not collected (earlier attempt in this observation)
- Watchlist qervas/ohao_engine: HTTP 404 from api.github.com/repos/qervas/ohao_engine; source not collected (earlier attempt in this observation)
- Watchlist bit-spirit/unmesh: HTTP 404 from api.github.com/repos/bit-spirit/unmesh; source not collected (earlier attempt in this observation)
- Watchlist gtwatts/ferrocut: HTTP 404 from api.github.com/repos/gtwatts/ferrocut; source not collected (earlier attempt in this observation)
- Watchlist justynberk/reel-kit: HTTP 404 from api.github.com/repos/justynberk/reel-kit; source not collected (earlier attempt in this observation)
- Watchlist xy952193312-creator/ai-studio-cep: HTTP 404 from api.github.com/repos/xy952193312-creator/ai-studio-cep; source not collected (earlier attempt in this observation)
- Watchlist ali-maruf/auteur: HTTP 404 from api.github.com/repos/ali-maruf/auteur; source not collected (earlier attempt in this observation)
- Watchlist upendrx/ai-video-editing-agent: HTTP 404 from api.github.com/repos/upendrx/ai-video-editing-agent; source not collected (earlier attempt in this observation)
- Watchlist gxwemedia/comfyui_gxnodes: HTTP 404 from api.github.com/repos/gxwemedia/comfyui_gxnodes; source not collected (earlier attempt in this observation)
- Watchlist ludovic111/kimchi: HTTP 404 from api.github.com/repos/ludovic111/kimchi; source not collected (earlier attempt in this observation)
- Watchlist blixvip/easyedit: HTTP 404 from api.github.com/repos/blixvip/easyedit; source not collected (earlier attempt in this observation)
- Watchlist wdfewwdev-web/tileweaver: HTTP 404 from api.github.com/repos/wdfewwdev-web/tileweaver; source not collected (earlier attempt in this observation)
- Watchlist barnine/barnine: HTTP 404 from api.github.com/repos/barnine/barnine; source not collected (earlier attempt in this observation)
- Watchlist kwebby/cutscript: HTTP 404 from api.github.com/repos/kwebby/cutscript; source not collected (earlier attempt in this observation)
- Watchlist megatih/subgenplayer: HTTP 404 from api.github.com/repos/megatih/subgenplayer; source not collected (earlier attempt in this observation)
- Watchlist pannagaja/retypo: HTTP 404 from api.github.com/repos/pannagaja/retypo; source not collected (earlier attempt in this observation)
- Watchlist sayamdev/context-desk: HTTP 404 from api.github.com/repos/sayamdev/context-desk; source not collected (earlier attempt in this observation)
- Watchlist jrspkmi-ai/scriberelay: HTTP 404 from api.github.com/repos/jrspkmi-ai/scriberelay; source not collected (earlier attempt in this observation)
- Watchlist rasashift/subtitle-craft: HTTP 404 from api.github.com/repos/rasashift/subtitle-craft; source not collected (earlier attempt in this observation)
- Watchlist revlinehq/revline: HTTP 404 from api.github.com/repos/revlinehq/revline; source not collected (earlier attempt in this observation)
- Watchlist sfx-tech/local-transcriber: HTTP 404 from api.github.com/repos/sfx-tech/local-transcriber; source not collected (earlier attempt in this observation)
- Watchlist luongminhphu/localsub-npu: HTTP 404 from api.github.com/repos/luongminhphu/localsub-npu; source not collected
- Watchlist aaronstanley78/ffmpeg-forge-cli: HTTP 404 from api.github.com/repos/aaronstanley78/ffmpeg-forge-cli; source not collected (earlier attempt in this observation)
- Watchlist backblaze-b2-samples/ai-video-dubbing-voice-clone-lip-sync: HTTP 404 from api.github.com/repos/backblaze-b2-samples/ai-video-dubbing-voice-clone-lip-sync; source not collected (earlier attempt in this observation)
- Watchlist klphp/svg-studio: HTTP 404 from api.github.com/repos/klphp/svg-studio; source not collected (earlier attempt in this observation)
- Watchlist in-piyush/immersive-web-design: HTTP 404 from api.github.com/repos/in-piyush/immersive-web-design; source not collected (earlier attempt in this observation)
- Watchlist pannagaja/retypo: HTTP 404 from api.github.com/repos/pannagaja/retypo; source not collected (earlier attempt in this observation)
- Watchlist klphp/svg-studio: HTTP 404 from api.github.com/repos/klphp/svg-studio; source not collected (earlier attempt in this observation)
- Watchlist oliverzdev/emile: HTTP 404 from api.github.com/repos/oliverzdev/emile; source not collected (earlier attempt in this observation)
- Watchlist openvalle/valle: HTTP 404 from api.github.com/repos/openvalle/valle; source not collected (earlier attempt in this observation)
- Watchlist jamieatgit/videopipeline: HTTP 404 from api.github.com/repos/jamieatgit/videopipeline; source not collected (earlier attempt in this observation)
- Watchlist gallowforge/filmforge: HTTP 404 from api.github.com/repos/gallowforge/filmforge; source not collected (earlier attempt in this observation)
- Watchlist upendrx/ai-video-editing-agent: HTTP 404 from api.github.com/repos/upendrx/ai-video-editing-agent; source not collected (earlier attempt in this observation)
- Watchlist open-montage-app/openmontage: HTTP 404 from api.github.com/repos/open-montage-app/openmontage; source not collected (earlier attempt in this observation)
- Watchlist edwardaiwang-svg/kinodraw: HTTP 404 from api.github.com/repos/edwardaiwang-svg/kinodraw; source not collected (earlier attempt in this observation)
- Watchlist revlinehq/revline: HTTP 404 from api.github.com/repos/revlinehq/revline; source not collected (earlier attempt in this observation)
- Watchlist reaperxd67/atlasforge-ai: HTTP 404 from api.github.com/repos/reaperxd67/atlasforge-ai; source not collected (earlier attempt in this observation)
- Watchlist devjay4561/flowpaper: HTTP 404 from api.github.com/repos/devjay4561/flowpaper; source not collected (earlier attempt in this observation)
- Watchlist sayamdev/context-desk: HTTP 404 from api.github.com/repos/sayamdev/context-desk; source not collected (earlier attempt in this observation)
- Watchlist jrspkmi-ai/scriberelay: HTTP 404 from api.github.com/repos/jrspkmi-ai/scriberelay; source not collected (earlier attempt in this observation)
- Watchlist namiduharshana/minutecanvas: HTTP 404 from api.github.com/repos/namiduharshana/minutecanvas; source not collected (earlier attempt in this observation)
- Watchlist tdi-true-digital-intelligence/t.d.i-labs-realestate-edit: HTTP 404 from api.github.com/repos/tdi-true-digital-intelligence/t.d.i-labs-realestate-edit; source not collected (earlier attempt in this observation)
- Watchlist diegochagas/gimphoto-ai: HTTP 404 from api.github.com/repos/diegochagas/gimphoto-ai; source not collected (earlier attempt in this observation)
- Watchlist reiarthur/photo-restorer: HTTP 404 from api.github.com/repos/reiarthur/photo-restorer; source not collected (earlier attempt in this observation)
- Watchlist jesserobbins/photo-restore: HTTP 404 from api.github.com/repos/jesserobbins/photo-restore; source not collected (earlier attempt in this observation)
- Watchlist tju-tomorrow/lingrui-cavanote: HTTP 404 from api.github.com/repos/tju-tomorrow/lingrui-cavanote; source not collected (earlier attempt in this observation)
- Watchlist devjay4561/flowpaper: HTTP 404 from api.github.com/repos/devjay4561/flowpaper; source not collected (earlier attempt in this observation)
- Watchlist namiduharshana/minutecanvas: HTTP 404 from api.github.com/repos/namiduharshana/minutecanvas; source not collected (earlier attempt in this observation)
- Watchlist amitbaz/music-production-ai-mentor: HTTP 404 from api.github.com/repos/amitbaz/music-production-ai-mentor; source not collected (earlier attempt in this observation)
- Watchlist agent9ether/vybe-studio-desktop: HTTP 404 from api.github.com/repos/agent9ether/vybe-studio-desktop; source not collected (earlier attempt in this observation)
- Watchlist motazjamil/sada-ivoice: HTTP 404 from api.github.com/repos/motazjamil/sada-ivoice; source not collected (earlier attempt in this observation)
- Watchlist voughtboysjj-rgb/ai-subtitle-generator: HTTP 404 from api.github.com/repos/voughtboysjj-rgb/ai-subtitle-generator; source not collected (earlier attempt in this observation)
- Watchlist megatih/subgenplayer: HTTP 404 from api.github.com/repos/megatih/subgenplayer; source not collected (earlier attempt in this observation)
- Watchlist jrspkmi-ai/scriberelay: HTTP 404 from api.github.com/repos/jrspkmi-ai/scriberelay; source not collected (earlier attempt in this observation)
- Watchlist sfx-tech/local-transcriber: HTTP 404 from api.github.com/repos/sfx-tech/local-transcriber; source not collected (earlier attempt in this observation)
- Watchlist luongminhphu/localsub-npu: HTTP 404 from api.github.com/repos/luongminhphu/localsub-npu; source not collected (earlier attempt in this observation)
- Watchlist emirhan2221/omni-describer: HTTP 404 from api.github.com/repos/emirhan2221/omni-describer; source not collected (earlier attempt in this observation)
- Watchlist rajbhx/deepdenoiser-max: HTTP 404 from api.github.com/repos/rajbhx/deepdenoiser-max; source not collected (earlier attempt in this observation)
- Watchlist amitbaz/music-production-ai-mentor: HTTP 404 from api.github.com/repos/amitbaz/music-production-ai-mentor; source not collected (earlier attempt in this observation)
- Watchlist nordup/askaboard: HTTP 404 from api.github.com/repos/nordup/askaboard; source not collected (earlier attempt in this observation)
- Watchlist tju-tomorrow/lingrui-cavanote: HTTP 404 from api.github.com/repos/tju-tomorrow/lingrui-cavanote; source not collected (earlier attempt in this observation)
- Watchlist barnine/barnine: HTTP 404 from api.github.com/repos/barnine/barnine; source not collected (earlier attempt in this observation)
- Watchlist sandalkuilang/dalang: HTTP 404 from api.github.com/repos/sandalkuilang/dalang; source not collected (earlier attempt in this observation)
- Watchlist edwardaiwang-svg/kinodraw: HTTP 404 from api.github.com/repos/edwardaiwang-svg/kinodraw; source not collected (earlier attempt in this observation)
- Watchlist oliverzdev/emile: HTTP 404 from api.github.com/repos/oliverzdev/emile; source not collected (earlier attempt in this observation)
- Watchlist reiarthur/photo-restorer: HTTP 404 from api.github.com/repos/reiarthur/photo-restorer; source not collected (earlier attempt in this observation)
- Watchlist jesserobbins/photo-restore: HTTP 404 from api.github.com/repos/jesserobbins/photo-restore; source not collected (earlier attempt in this observation)
- Watchlist rajbhx/deepdenoiser-max: HTTP 404 from api.github.com/repos/rajbhx/deepdenoiser-max; source not collected (earlier attempt in this observation)
- Hugging Face image-to-video: Source response exceeded the 2 MB collection limit

## PhotoCull

Photography, restoration & color · Model-assisted photo selection and media asset retrieval

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Review a shoot on macOS with blink and burst suggestions before moving the selected ratings into Lightroom Classic.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/theodorebeaupre-prog/photocull/blob/main/LICENSE)
- **Creative results · documented:** The source documents keyboard review, a release and distinct export paths for Lightroom Classic and the cloud desktop app. [Source](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/theodorebeaupre-prog/photocull/releases/tag/v0.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT covers PhotoCull’s application source. Apple Vision and the receiving editor have separate terms. The scoped analysis is local. A Lightroom subscription is a separate cost if that editor is selected. [Source](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)

Blurry-frame and eye-state suggestions can disagree with intent. The authors note that the cloud Lightroom app’s behavior for RAW rating sidecars varies by version. Source and documentation review.

### How it uses AI

PhotoCull uses Apple Vision for local face landmark analysis and combines those signals with sharpness, capture timing and burst similarity for an editable first pass. [Source](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)

### Introduction

PhotoCull uses Apple Vision for local face landmark analysis and combines those signals with sharpness, capture timing and burst similarity for an editable first pass. [Source 1](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)

### What it is good for

Review a shoot on macOS with blink and burst suggestions before moving the selected ratings into Lightroom Classic. [Source 1](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)

### Demo & examples

The source documents keyboard review, a release and distinct export paths for Lightroom Classic and the cloud desktop app. [Source 1](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)

1. Select the maintainer’s package route or the documented Xcode and XcodeGen build for macOS 14 or later.
2. Open a small copied shoot and identify the sidecar import behavior of the receiving photo editor.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)

1. Analyze the group and compare blinks, subject expression and the preferred frame in each burst.
2. Adjust suggested keep and reject choices manually.
3. Write ratings to matching sidecars and verify them in the target editor before working on the full shoot.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)

- **Hardware:** The maintainer specifies macOS 14 or later. The requirements shown do not specify a CPU family, minimum memory or free storage amount.
- **Software:** Apple Vision ships with the target OS. The source build adds Xcode and XcodeGen. The optional export workflow uses a separate editor.
- **Platforms:** Documented for macOS 14 or later. Confirm availability for the Mac architecture and the exact photo editor version.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/theodorebeaupre-prog/photocull/blob/main/LICENSE) [Source 2](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT covers PhotoCull’s application source. Apple Vision and the receiving editor have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The scoped analysis is local. A Lightroom subscription is a separate cost if that editor is selected.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)

### Limitations

Blurry-frame and eye-state suggestions can disagree with intent. The authors note that the cloud Lightroom app’s behavior for RAW rating sidecars varies by version. [Source 1](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/theodorebeaupre-prog/photocull)
- [Documentation](https://github.com/theodorebeaupre-prog/photocull/blob/main/README.md)

## Facet Photo

Photography, restoration & color · Model-assisted photo selection and media asset retrieval

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Find candidate pictures of a sitter across a mixed photo shoot before manually grouping and rating them.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/adam-patrik/facet-photo/blob/main/LICENSE)
- **Creative results · documented:** The publisher documents a results grid, correction and naming of face groups, and an optional provider lookup for difficult side views. [Source](https://github.com/adam-patrik/facet-photo/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/adam-patrik/facet-photo/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT covers the application. Check terms for YuNet, SFace, TypeSafe Jev and optional OpenAI models separately. The local face scan uses device resources. Provider analysis can transmit a resized preview and can incur per-image charges. [Source](https://github.com/adam-patrik/facet-photo/blob/main/README.md)

Confirm portrait permissions and group assignments. Local recognition can miss a face or mix people, and online fallback changes the upload policy. Source and documentation review.

### How it uses AI

Facet Photo uses the YuNet and SFace models through OpenCV for local face detection and grouping. It also offers a separate provider-assisted categorization path. [Source](https://github.com/adam-patrik/facet-photo/blob/main/README.md)

### Introduction

Facet Photo uses the YuNet and SFace models through OpenCV for local face detection and grouping. It also offers a separate provider-assisted categorization path. [Source 1](https://github.com/adam-patrik/facet-photo/blob/main/README.md)

### What it is good for

Find candidate pictures of a sitter across a mixed photo shoot before manually grouping and rating them. [Source 1](https://github.com/adam-patrik/facet-photo/blob/main/README.md)

### Demo & examples

The publisher documents a results grid, correction and naming of face groups, and an optional provider lookup for difficult side views. [Source 1](https://github.com/adam-patrik/facet-photo/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/adam-patrik/facet-photo/blob/main/README.md)

1. Use the corresponding macOS or Windows launcher and the documented Python 3.10 or newer environment.
2. Open an authorized shoot sample and select local face grouping first. Configure a separate provider only for the functions that need it.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/adam-patrik/facet-photo/blob/main/README.md)

1. Run Find faces on a small folder and compare sample clusters with the originals.
2. Correct mixed groups, split identities and missed side views before applying labels.
3. Check whether a folder sort will copy or move files and preserve paired RAW, JPEG and sidecar files.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/adam-patrik/facet-photo/blob/main/README.md)

- **Hardware:** The documented local face recognition uses a CPU thread. A general hardware minimum is not documented.
- **Software:** Python 3.10 or newer, the app’s documented dependencies and local OpenCV models. Optional remote operations need the chosen provider account.
- **Platforms:** The published setup covers macOS 11 or later and Windows 10 or later.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/adam-patrik/facet-photo/blob/main/LICENSE) [Source 2](https://github.com/adam-patrik/facet-photo/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT covers the application. Check terms for YuNet, SFace, TypeSafe Jev and optional OpenAI models separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The local face scan uses device resources. Provider analysis can transmit a resized preview and can incur per-image charges.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/adam-patrik/facet-photo/blob/main/README.md)

### Limitations

Confirm portrait permissions and group assignments. Local recognition can miss a face or mix people, and online fallback changes the upload policy. [Source 1](https://github.com/adam-patrik/facet-photo/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/adam-patrik/facet-photo)
- [Documentation](https://github.com/adam-patrik/facet-photo/blob/main/README.md)

## CullAI

Photography, restoration & color · Model-assisted photo selection and media asset retrieval

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Try a cross-platform RAW photo shortlist with configurable scoring and export the human-reviewed ratings as XMP.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/AshminDhungana/CullAI/blob/main/LICENSE)
- **Creative results · documented:** The source describes scoring presets, duplicate grouping and XMP stars and colors for Lightroom Classic and Capture One. The current official releases endpoint did not return a packaged release during review. [Source](https://github.com/AshminDhungana/CullAI/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/AshminDhungana/CullAI/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT covers the application code. Evaluate the terms of the selected model, provider and receiving editor separately. Local Ollama can avoid provider charges aside from resource costs. A remote scoring provider can receive resized image previews and charge for requests. [Source](https://github.com/AshminDhungana/CullAI/blob/main/README.md)

The app’s description of local RAW handling applies separately from provider scoring. Assess its choices on the intended shoot and protect the original rating sidecars. Source and documentation review.

### How it uses AI

CullAI combines local face and eye analysis with optional model-based scoring across several image qualities. The chosen model can be a local Ollama provider or a hosted API. [Source](https://github.com/AshminDhungana/CullAI/blob/main/README.md)

### Introduction

CullAI combines local face and eye analysis with optional model-based scoring across several image qualities. The chosen model can be a local Ollama provider or a hosted API. [Source 1](https://github.com/AshminDhungana/CullAI/blob/main/README.md)

### What it is good for

Try a cross-platform RAW photo shortlist with configurable scoring and export the human-reviewed ratings as XMP. [Source 1](https://github.com/AshminDhungana/CullAI/blob/main/README.md)

### Demo & examples

The source describes scoring presets, duplicate grouping and XMP stars and colors for Lightroom Classic and Capture One. The current official releases endpoint did not return a packaged release during review. [Source 1](https://github.com/AshminDhungana/CullAI/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/AshminDhungana/CullAI/blob/main/README.md)

1. Use the documented Electron source build for the target OS and its native RAW build dependencies.
2. Select the appropriate vision-capable provider and check its treatment of previews. Confirm the XMP workflow with a copied shoot.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/AshminDhungana/CullAI/blob/main/README.md)

1. Scan a small group containing representative RAW and JPEG files.
2. Review predicted scores and face flags, then correct a few selections.
3. Export XMP and verify that the photo editor imports the intended rating and color values.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/AshminDhungana/CullAI/blob/main/README.md)

- **Hardware:** The reviewed guide does not give one RAM or VRAM minimum for every provider. A local vision model has its own requirements.
- **Software:** The documented source route uses Node.js, Electron and platform-specific native build tools for RAW support. A configured model provider performs the AI scoring.
- **Platforms:** The source build documents Windows, macOS and Linux. Current installable packages were not independently confirmed.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/AshminDhungana/CullAI/blob/main/LICENSE) [Source 2](https://github.com/AshminDhungana/CullAI/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT covers the application code. Evaluate the terms of the selected model, provider and receiving editor separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local Ollama can avoid provider charges aside from resource costs. A remote scoring provider can receive resized image previews and charge for requests.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/AshminDhungana/CullAI/blob/main/README.md)

### Limitations

The app’s description of local RAW handling applies separately from provider scoring. Assess its choices on the intended shoot and protect the original rating sidecars. [Source 1](https://github.com/AshminDhungana/CullAI/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/AshminDhungana/CullAI)
- [Documentation](https://github.com/AshminDhungana/CullAI/blob/main/README.md)

## AVILA

Archives, media restoration & collections · Accessible media & assistive creation · Creative publishing & presentation

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Draft contextual alt text for digital collection images and review it against the catalog record before publishing.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/sul-rds/avila/blob/main/LICENSE)
- **Creative results · documented:** The Stanford University Libraries project shows example collections and supplies Gemma-3 and Qwen2.5-VL notebooks, prompts and environment files. [Source](https://github.com/sul-rds/avila/blob/main/README.md) [Source](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/sul-rds/avila/blob/main/README.md) [Source](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT covers the supplied software. Model, collection image and catalog metadata terms are independent. The provided notebooks can use supported local environments and downloaded weights. Hosted inference and media rights have separate conditions. [Source](https://github.com/sul-rds/avila/blob/main/README.md) [Source](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)

Metadata context can improve specificity or amplify errors. Review the text with an editor and test its usefulness with the relevant audience. Source and documentation review.

### How it uses AI

The notebooks use vision-language models to describe images with optional item-level metadata or existing description text. They let an editor compare drafts produced with and without that context. [Source](https://github.com/sul-rds/avila/blob/main/README.md) [Source](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)

### Introduction

The notebooks use vision-language models to describe images with optional item-level metadata or existing description text. They let an editor compare drafts produced with and without that context. [Source 1](https://github.com/sul-rds/avila/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source 3](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)

### What it is good for

Draft contextual alt text for digital collection images and review it against the catalog record before publishing. [Source 1](https://github.com/sul-rds/avila/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source 3](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)

### Demo & examples

The Stanford University Libraries project shows example collections and supplies Gemma-3 and Qwen2.5-VL notebooks, prompts and environment files. [Source 1](https://github.com/sul-rds/avila/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source 3](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/sul-rds/avila/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source 3](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)

1. Read the intended notebook and choose the supplied CUDA or Apple MLX environment configuration that fits the model path.
2. Select a small set of permitted images and relevant, verified catalog fields.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/sul-rds/avila/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source 3](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)

1. Generate a draft from the image and then a second draft with catalog context.
2. Check visual descriptions and attributed names, places and dates against the available record.
3. Edit the text for the image’s role on the page and get accessibility review before publishing.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/sul-rds/avila/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source 3](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)

- **Hardware:** The repository supplies distinct Apple MLX and CUDA environments. Confirm memory requirements for the selected checkpoint. A universal minimum is not documented.
- **Software:** The corresponding notebook environment, selected vision-language checkpoint and project prompts. A browser or notebook viewer can present the outputs.
- **Platforms:** The repository includes CUDA and Apple MLX environment configurations. Confirm the actual model and host compatibility before selection.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/sul-rds/avila/blob/main/LICENSE) [Source 2](https://github.com/sul-rds/avila/blob/main/README.md) [Source 3](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source 4](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)

- **Code:** MIT
- **Weights:** MIT covers the supplied software. Model, collection image and catalog metadata terms are independent.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The provided notebooks can use supported local environments and downloaded weights. Hosted inference and media rights have separate conditions.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/sul-rds/avila/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source 3](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)

### Limitations

Metadata context can improve specificity or amplify errors. Review the text with an editor and test its usefulness with the relevant audience. [Source 1](https://github.com/sul-rds/avila/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/sul-rds/avila/main/apple_mlx_conda_env.yml) [Source 3](https://raw.githubusercontent.com/sul-rds/avila/main/cuda_conda_env.yml)

### Get the tool

- [Repository](https://github.com/sul-rds/avila)
- [Documentation](https://github.com/sul-rds/avila/blob/main/README.md)

## Spatial Audio Dashboard

Machine-assisted spatial sound and surround post · Spatial audio & volumetric media · Audio, music & voice

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Sketch spatial movement for a sound cue by translating a short motion description into an audible trajectory.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/LICENSE)
- **Creative results · documented:** The local dashboard documents an animated 3D source position, speaker meters and a stereo monitoring mix. It supplies a test tone and supports audio-file inputs. [Source](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT covers the source. Llama 3 weights and any sound samples have separate terms. The documented path uses local resources. It needs a local model download and compute for trajectory generation. [Source](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)

The stereo monitor is a preview of the spatial movement. Check the resulting coordinates and use measurements or listening tests on the intended speaker array. Source and documentation review.

### How it uses AI

The dashboard asks a local Llama 3 model to emit timed azimuth and elevation points. Its VBAP renderer then uses those points to move a mono source in a virtual 12-speaker geometry. [Source](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)

### Introduction

The dashboard asks a local Llama 3 model to emit timed azimuth and elevation points. Its VBAP renderer then uses those points to move a mono source in a virtual 12-speaker geometry. [Source 1](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)

### What it is good for

Sketch spatial movement for a sound cue by translating a short motion description into an audible trajectory. [Source 1](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)

### Demo & examples

The local dashboard documents an animated 3D source position, speaker meters and a stereo monitoring mix. It supplies a test tone and supports audio-file inputs. [Source 1](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)

1. Set up the documented Python 3.10 or newer environment and its audio libraries.
2. Prepare a compatible Ollama model and a short mono source for the local browser interface.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)

1. Describe one simple movement and inspect the resulting trajectory before rendering.
2. Compare the headphones preview with a manually set path and identify abrupt moves or gain changes.
3. Use the preview to plan an exhibit or sound cue. Recreate and verify the motion for the final playback system.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)

- **Hardware:** The source does not specify a minimum GPU, RAM or storage figure. The local LLM and audio output requirements depend on the host.
- **Software:** Python 3.10 or newer, Dash and the documented audio stack, a local Ollama setup and the supported Llama 3 model for prompt-driven movement.
- **Platforms:** The visual controls run in a local browser with the Python backend. Exact platform and audio-driver compatibility is not documented.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/LICENSE) [Source 2](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source 3](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)

- **Code:** MIT
- **Weights:** MIT covers the source. Llama 3 weights and any sound samples have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The documented path uses local resources. It needs a local model download and compute for trajectory generation.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)

### Limitations

The stereo monitor is a preview of the spatial movement. Check the resulting coordinates and use measurements or listening tests on the intended speaker array. [Source 1](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/main/ai_trajectory.py)

### Get the tool

- [Repository](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard)
- [Documentation](https://github.com/Gopreeth-P/Vector-Base-Amplitude-Panning-VBAP-Spatial-Audio-Dashboard/blob/main/README.md)

## Glucose Media Player

Accessible media & assistive creation · Editing, captions & post-production · Accessible live captions and signed media

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Review a local draft caption track while playing a source video on a Windows workstation.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete EUPL 1.2 software grant and compatible-license appendix. The copyright and redistributing terms apply to the scoped player. Runtime and model terms are independent. [Source](https://github.com/rudi-q/glucose_media_player/blob/main/LICENSE)
- **Creative results · documented:** Current developer materials show generated captions ahead of playback and a timeline indicating readiness. The settings document first-use model selection. [Source](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/rudi-q/glucose_media_player/releases/tag/v4.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** EUPL 1.2 applies to the application. Whisper checkpoints and any additional transcription or translation weights use separate terms. Local model processing requires local compute, initial transfer and disk. No metered transcription API is documented for the assessed route. [Source](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)

Check target language support, processing lead time and subtitle quality on actual speech. Translation is a separate source of error. Source and documentation review.

### How it uses AI

The player uses on-device Whisper for timed speech recognition and documents local translation and whole-file transcription in addition to its playback route. [Source](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)

### Introduction

The player uses on-device Whisper for timed speech recognition and documents local translation and whole-file transcription in addition to its playback route. [Source 1](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)

### What it is good for

Review a local draft caption track while playing a source video on a Windows workstation. [Source 1](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)

### Demo & examples

Current developer materials show generated captions ahead of playback and a timeline indicating readiness. The settings document first-use model selection. [Source 1](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)

1. Use the current official Windows distribution and verify its release information.
2. Choose the appropriate locally cached model for the clip and intended language.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)

1. Open a short authorized clip and preview draft captions during playback.
2. Inspect the full-track output for timing, readability and hard-to-hear speech.
3. Keep the original clip and use the reviewed captions as an editorial draft.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)

- **Hardware:** Inference hardware and memory vary with the selected model and backend. The current project focuses on Windows and gives no universal model-specific resource minimum.
- **Software:** Windows package with the documented Rust/Tauri player and local model component. Required model assets are managed in settings.
- **Platforms:** The published app targets Windows. Scope the current review to the documented installer and model route.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/rudi-q/glucose_media_player/blob/main/LICENSE) [Source 2](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)

- **Code:** EUPL-1.2
- **Weights:** EUPL 1.2 applies to the application. Whisper checkpoints and any additional transcription or translation weights use separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local model processing requires local compute, initial transfer and disk. No metered transcription API is documented for the assessed route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)

### Limitations

Check target language support, processing lead time and subtitle quality on actual speech. Translation is a separate source of error. [Source 1](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/rudi-q/glucose_media_player)
- [Documentation](https://github.com/rudi-q/glucose_media_player/blob/main/README.md)

## Miko

Avatars, digital humans & lip sync · Interactive, immersive & live media · Games & production pipelines

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Rehearse an original talking 3D desktop character using a local language model and a permissioned voice reference.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU grant and compared its operative terms, warranty, liability and standard application appendix to the retained reference. Separate weights, media, plug-ins and services may have their own terms. [Source](https://github.com/danukim/Miko/blob/main/LICENSE)
- **Creative results · documented:** The documentation describes two distinct synthesis routes and names a Unity desktop implementation. The reviewed scope uses the local GPT-SoVITS route. [Source](https://github.com/danukim/Miko/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/danukim/Miko/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/danukim/Miko/releases/tag/v3.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Code, Unity runtime, avatar and synthesized voice/model rights are separate. Use only consented sample audio and assets. Local processing uses machine resources. The optional Fish Audio service has separate terms and charges. [Source](https://github.com/danukim/Miko/blob/main/README.md)

Review pronunciation, latency, motion and privacy using representative dialogue. Memory and device-control features are outside this creative scope. Source and documentation review.

### How it uses AI

The Windows project combines an Ollama conversational model, provider-selected synthesis and a Unity avatar for rendered speech and lip synchronization. [Source](https://github.com/danukim/Miko/blob/main/README.md)

### Introduction

The Windows project combines an Ollama conversational model, provider-selected synthesis and a Unity avatar for rendered speech and lip synchronization. [Source 1](https://github.com/danukim/Miko/blob/main/README.md)

### What it is good for

Rehearse an original talking 3D desktop character using a local language model and a permissioned voice reference. [Source 1](https://github.com/danukim/Miko/blob/main/README.md)

### Demo & examples

The documentation describes two distinct synthesis routes and names a Unity desktop implementation. The reviewed scope uses the local GPT-SoVITS route. [Source 1](https://github.com/danukim/Miko/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/danukim/Miko/blob/main/README.md)

1. Prepare the documented Windows and Ollama environment and inspect the project’s avatar and voice dependencies.
2. Use the locally configured GPT-SoVITS route and select an approved voice and character asset.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/danukim/Miko/blob/main/README.md)

1. Load an authorized avatar and enter a brief scripted rehearsal prompt.
2. Compare timing and lip motion as the character speaks.
3. Adjust the model and voice separately and document the named configuration for future sessions.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/danukim/Miko/blob/main/README.md)

- **Hardware:** The README recommends CUDA GPU support for local synthesis and describes a separate hosted route. A performance minimum for the scoped route is unspecified.
- **Software:** Windows desktop code, Unity avatar/runtime, Ollama model and GPT-SoVITS voice dependencies. Fish Audio is an optional separate cloud path.
- **Platforms:** Windows 10/11 x64 is the documented application target.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/danukim/Miko/blob/main/LICENSE) [Source 2](https://github.com/danukim/Miko/blob/main/README.md)

- **Code:** GPL-3.0
- **Weights:** Code, Unity runtime, avatar and synthesized voice/model rights are separate. Use only consented sample audio and assets.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local processing uses machine resources. The optional Fish Audio service has separate terms and charges.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/danukim/Miko/blob/main/README.md)

### Limitations

Review pronunciation, latency, motion and privacy using representative dialogue. Memory and device-control features are outside this creative scope. [Source 1](https://github.com/danukim/Miko/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/danukim/Miko)
- [Documentation](https://github.com/danukim/Miko/blob/main/README.md)

## VEFX-Bench

Video, animation & film · VFX, compositing & relighting · Data art & scientific visualization

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Compare AI video-edit and effect outputs against a structured reference task and a human editorial review.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete Apache 2.0 software conditions through the end of the operative terms. Compared the formatting and notice wording with the reference. The file stops before the example application appendix. Model and data terms remain separate. [Source](https://github.com/Visko-Platform/VEFX-Bench/blob/main/LICENSE)
- **Creative results · documented:** The project authors publish example techniques and reward-model material. Read the model and protocol notes to understand what scores measure. [Source](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Apache-2.0 covers the reviewed software. Check checkpoint, underlying model and dataset terms separately. Local runs require compute, output storage and downloads. Provider and GPU access may add costs. [Source](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)

A benchmark score reflects its defined tasks and model. Use material from the actual edit pipeline and check failure modes directly. Source and documentation review.

### How it uses AI

The project supplies a model-based benchmark and reward-model route for evaluating visual editing/effects. Its research packages keep selected examples and workflows separate from the evaluation software. [Source](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)

### Introduction

The project supplies a model-based benchmark and reward-model route for evaluating visual editing/effects. Its research packages keep selected examples and workflows separate from the evaluation software. [Source 1](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)

### What it is good for

Compare AI video-edit and effect outputs against a structured reference task and a human editorial review. [Source 1](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)

### Demo & examples

The project authors publish example techniques and reward-model material. Read the model and protocol notes to understand what scores measure. [Source 1](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)

1. Use the documented Python and CUDA-compatible PyTorch environment and install the evaluation package in that environment.
2. Select the exact evaluation data and released model that match your comparison and check their terms.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)

1. Choose a small set of comparable edit requests and outputs.
2. Run the scoped evaluation and compare its signal with human inspection of timing, unintended changes and artifacts.
3. Keep the inputs and task settings with the results.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)

- **Hardware:** Compute needs depend on the 32B or other configuration, batching and video resolution. The cited sources do not provide a universal minimum.
- **Software:** PyTorch and project dependencies, appropriate checkpoint and benchmark data. Optional acceleration must fit the selected CUDA and platform versions.
- **Platforms:** The documented evaluation primarily targets Python and CUDA. Other platform support requires separate confirmation.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Visko-Platform/VEFX-Bench/blob/main/LICENSE) [Source 2](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** Apache-2.0 covers the reviewed software. Check checkpoint, underlying model and dataset terms separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local runs require compute, output storage and downloads. Provider and GPU access may add costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)

### Limitations

A benchmark score reflects its defined tasks and model. Use material from the actual edit pipeline and check failure modes directly. [Source 1](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Visko-Platform/VEFX-Bench)
- [Documentation](https://github.com/Visko-Platform/VEFX-Bench/blob/main/README.md)

## PixelForge

Games & production pipelines · Images & design

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Produce and inspect a layered original walking sprite for a small game prototype.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ervareza/agent-skill-pixel-art/blob/main/LICENSE)
- **Creative results · documented:** The author documents layered multi-directional characters, named palettes, tool commands and browser inspection tools. Its examples show the intended editable output. [Source](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT engine license does not cover third-party font, character reference, model and generated media terms. Local asset tooling uses machine resources. Hosting and model-access cost depend on the configured agent. [Source](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)

Review style consistency, drawing layers, transparent edges and idle/walk cycles manually before final asset use. Source and documentation review.

### How it uses AI

The project couples an AI-agent authoring workflow with a Python asset engine and visual tooling for rigs, palette choices and animation exports. [Source](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)

### Introduction

The project couples an AI-agent authoring workflow with a Python asset engine and visual tooling for rigs, palette choices and animation exports. [Source 1](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)

### What it is good for

Produce and inspect a layered original walking sprite for a small game prototype. [Source 1](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)

### Demo & examples

The author documents layered multi-directional characters, named palettes, tool commands and browser inspection tools. Its examples show the intended editable output. [Source 1](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)

1. Use the documented Python tools and one compatible agent host.
2. Review the selected palette, rig templates and asset references before working on an original character.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)

1. Plan one small character and ask the model to generate a layered movement proof.
2. Inspect frames, seams and silhouettes in the preview tooling.
3. Export a small sheet and verify placement and animation in the receiving game.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)

- **Hardware:** The software does not specify a universal hardware minimum. The selected model-backed host determines inference requirements.
- **Software:** Python packages for the asset tools and a supported agent environment. Browser previews and game import targets have separate requirements.
- **Platforms:** The docs list multiple agent hosts. Reproducibility for the chosen operating system and target engine needs review.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/ervareza/agent-skill-pixel-art/blob/main/LICENSE) [Source 2](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)

- **Code:** MIT
- **Weights:** The MIT engine license does not cover third-party font, character reference, model and generated media terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local asset tooling uses machine resources. Hosting and model-access cost depend on the configured agent.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)

### Limitations

Review style consistency, drawing layers, transparent edges and idle/walk cycles manually before final asset use. [Source 1](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/ervareza/agent-skill-pixel-art)
- [Documentation](https://github.com/ervareza/agent-skill-pixel-art/blob/main/README.md)

## Szurubooru Companion

Mobile, edge & on-device creation · Archives, media restoration & collections

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Build an annotated, permissioned reference library and check generated tags before using them in an archive.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/jakedev796/SzurubooruCompanion/blob/main/LICENSE)
- **Creative results · documented:** Its docs describe a backend, browser extension and mobile routes, with separately controlled AI tagging and media operations. [Source](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/jakedev796/SzurubooruCompanion/releases/tag/v1.3.13-mobile)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT covers the project code. Tagger weights, hosted libraries and reference media must be reviewed separately. Local tagging uses compute and storage. A hosted library or networked workflow carries separate costs. [Source](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)

Review tags for context and inappropriate subject assumptions. Intake tools do not establish permission to retain or republish source media. Source and documentation review.

### How it uses AI

The project integrates the WD14 visual tagger in its media intake application, with support for uploading and reviewing media in a Szurubooru library. [Source](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)

### Introduction

The project integrates the WD14 visual tagger in its media intake application, with support for uploading and reviewing media in a Szurubooru library. [Source 1](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)

### What it is good for

Build an annotated, permissioned reference library and check generated tags before using them in an archive. [Source 1](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)

### Demo & examples

Its docs describe a backend, browser extension and mobile routes, with separately controlled AI tagging and media operations. [Source 1](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)

1. Prepare the documented backend and a supported Szurubooru instance.
2. Choose the appropriate tagger model and a documented client or local upload workflow.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)

1. Import a small number of authorized images and inspect inferred tags, false matches and useful omissions.
2. Edit the tags and test a known search before processing a larger archive.
3. Review client permissions and storage access for recurring ingestion.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)

- **Hardware:** The source describes CPU and GPU tagging routes. Minimum memory and performance depend on the exact model and batch.
- **Software:** Project backend, supported client, Szurubooru and WD14 model assets. Browser or mobile dependencies vary by selected route.
- **Platforms:** The docs identify a browser extension and separate mobile client. Check their OS and runtime versions for the chosen workflow.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/jakedev796/SzurubooruCompanion/blob/main/LICENSE) [Source 2](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT covers the project code. Tagger weights, hosted libraries and reference media must be reviewed separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local tagging uses compute and storage. A hosted library or networked workflow carries separate costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)

### Limitations

Review tags for context and inappropriate subject assumptions. Intake tools do not establish permission to retain or republish source media. [Source 1](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/jakedev796/SzurubooruCompanion)
- [Documentation](https://github.com/jakedev796/SzurubooruCompanion/blob/main/README.md)

## SMPTE-Copilot

Archives, media restoration & collections · Video, animation & film · Editing, captions & post-production

First complete Scout guide for this tool.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Test retrieving a source clip from a small authorized media collection using text and audiovisual metadata.

Evidence checked: 2026-11-30. No local execution implied.

Why Experimental: The current project describes its multimodal archive search implementation as a prototype with a modular research setup. https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/qualabs/SMPTE-Copilot/blob/main/LICENSE)
- **Creative results · documented:** The author documents modular ingestion, queries and API examples for a prototype. Review retrieved source paths and outputs for a representative archive. [Source](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The Apache project code, model, provider and ingested media terms each apply separately. Local indexing uses disk and compute. Hosted model routes have separately governed access and costs. [Source](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)

The source calls the current tool a prototype. Retrieval results need an editorial provenance and coverage check. Source and documentation review.

### How it uses AI

The repository includes model-backed embedding and language modules and separate loaders for text, audio and video. The hybrid workflow retrieves material by associated meaning. [Source](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)

### Introduction

The repository includes model-backed embedding and language modules and separate loaders for text, audio and video. The hybrid workflow retrieves material by associated meaning. [Source 1](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)

### What it is good for

Test retrieving a source clip from a small authorized media collection using text and audiovisual metadata. [Source 1](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)

### Demo & examples

The author documents modular ingestion, queries and API examples for a prototype. Review retrieved source paths and outputs for a representative archive. [Source 1](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)

1. Use the documented project execution environment and select the permitted embedding and language backends.
2. Use a small local test asset collection and verify the indexing and storage configuration.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)

1. Index several clips with distinct subjects or dialogue.
2. Query by a known concept and inspect whether matches return the expected clip and metadata.
3. Check misses and source provenance before adding a larger catalog.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)

- **Hardware:** Compute and storage depend on modality and selected providers. The README does not give a universal system requirement.
- **Software:** Project’s documented environment and selected embedding/runtime and language backends. Separate media loading dependencies apply.
- **Platforms:** The source describes a development/prototype execution route. Confirm any platform-specific media stack separately.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/qualabs/SMPTE-Copilot/blob/main/LICENSE) [Source 2](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** The Apache project code, model, provider and ingested media terms each apply separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local indexing uses disk and compute. Hosted model routes have separately governed access and costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)

### Limitations

The source calls the current tool a prototype. Retrieval results need an editorial provenance and coverage check. [Source 1](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/qualabs/SMPTE-Copilot)
- [Documentation](https://github.com/qualabs/SMPTE-Copilot/blob/main/README.md)

## ComfyUI-CausalForcing

Node-based motion graphics and procedural handoffs · Video, animation & film

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Generate a short reference take using an authored ComfyUI graph connected to a pinned autoregressive video pipeline.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/LICENSE)
- **Creative results · documented:** The maintainer reports frame comparison and measured timings on one RTX system and separates real-weight testing from CPU-only validation. [Source](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/releases/tag/v0.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The node grant, upstream code and selected models or adapters have distinct terms. Local video generation uses GPU resources and storage for checkpoints. Initial model download is required. [Source](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)

The documented test applies to short outputs and the specifically recorded machine. Changing temporal length or precision requires separate validation. Source and documentation review.

### How it uses AI

This integration exposes official Causal Forcing and Causal Forcing++ checkpoints through ComfyUI jobs while running the separately pinned inference environment. [Source](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)

### Introduction

This integration exposes official Causal Forcing and Causal Forcing++ checkpoints through ComfyUI jobs while running the separately pinned inference environment. [Source 1](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)

### What it is good for

Generate a short reference take using an authored ComfyUI graph connected to a pinned autoregressive video pipeline. [Source 1](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)

### Demo & examples

The maintainer reports frame comparison and measured timings on one RTX system and separates real-weight testing from CPU-only validation. [Source 1](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)

1. Prepare the documented ComfyUI and WSL2/Linux inference environment, with the pinned upstream code and compatible CUDA/FlashAttention versions.
2. Obtain the exact official checkpoint and configure the node’s runner according to its instructions.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)

1. Use a small prompt and one of the verified short clip configurations.
2. Generate a reference take and inspect frame consistency and latency before changing the model or length.
3. Save the graph and its versioned upstream configuration with the outputs.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)

- **Hardware:** The current comparison uses a specific 32 GB GPU setup and reports per-model peaks. Other resolutions, lengths and smaller GPUs are unverified.
- **Software:** Named ComfyUI release, CUDA-oriented PyTorch and FlashAttention, pinned upstream code and selected Wan/Causal Forcing weights.
- **Platforms:** Real-weight review evidence in the source uses Windows 11 with WSL2 Ubuntu 24.04. Native Linux and other GPU configurations have different reported test status.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/LICENSE) [Source 2](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** The node grant, upstream code and selected models or adapters have distinct terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local video generation uses GPU resources and storage for checkpoints. Initial model download is required.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)

### Limitations

The documented test applies to short outputs and the specifically recorded machine. Changing temporal length or precision requires separate validation. [Source 1](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing)
- [Documentation](https://github.com/hiroki-abe-58/ComfyUI-CausalForcing/blob/main/README.md)

## clip-retrieval

Model-assisted photo selection and media asset retrieval · Data art & scientific visualization · Archives, media restoration & collections

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Index a permitted reference-image collection and search for related compositions using a text or visual query.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/rom1504/clip-retrieval/blob/main/LICENSE)
- **Creative results · documented:** Developer docs provide inference, index and query examples. The throughput numbers are tied to the author’s own device and input scale. [Source](https://github.com/rom1504/clip-retrieval/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/rom1504/clip-retrieval/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/rom1504/clip-retrieval/releases/tag/2.45.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT covers the reviewed software. Model and image-library rights apply separately. Local embedding and indexing use compute and disk. Hosted querying or accelerator capacity can have separate costs. [Source](https://github.com/rom1504/clip-retrieval/blob/main/README.md)

Semantic retrieval can omit unusual visual references and favor training associations. Treat ranking as a tool for editorial discovery. Source and documentation review.

### How it uses AI

The project computes CLIP embeddings and builds a retrieval stack for visual similarity. Documented components support batch inference, indexed search and downstream clients. [Source](https://github.com/rom1504/clip-retrieval/blob/main/README.md)

### Introduction

The project computes CLIP embeddings and builds a retrieval stack for visual similarity. Documented components support batch inference, indexed search and downstream clients. [Source 1](https://github.com/rom1504/clip-retrieval/blob/main/README.md)

### What it is good for

Index a permitted reference-image collection and search for related compositions using a text or visual query. [Source 1](https://github.com/rom1504/clip-retrieval/blob/main/README.md)

### Demo & examples

Developer docs provide inference, index and query examples. The throughput numbers are tied to the author’s own device and input scale. [Source 1](https://github.com/rom1504/clip-retrieval/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/rom1504/clip-retrieval/blob/main/README.md)

1. Install the documented Python package and choose the appropriate CLIP model and inference backend.
2. Set up a local index and review its resource needs for the initial image set.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/rom1504/clip-retrieval/blob/main/README.md)

1. Start with a small local collection and index its reference images.
2. Compare matching results for a few concepts and image queries.
3. Inspect false matches and make reviewable tags or collections before applying a large batch.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/rom1504/clip-retrieval/blob/main/README.md)

- **Hardware:** GPU acceleration affects index throughput. The project describes CPU and GPU controls and an example benchmark, without a universal minimum.
- **Software:** Python with the project package, chosen CLIP checkpoint and documented vector index components. Optional serving and UIs need their own dependencies.
- **Platforms:** The current developer docs describe Python and Linux-oriented example commands. Confirm device/runtime support for the target environment.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/rom1504/clip-retrieval/blob/main/LICENSE) [Source 2](https://github.com/rom1504/clip-retrieval/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT covers the reviewed software. Model and image-library rights apply separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local embedding and indexing use compute and disk. Hosted querying or accelerator capacity can have separate costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/rom1504/clip-retrieval/blob/main/README.md)

### Limitations

Semantic retrieval can omit unusual visual references and favor training associations. Treat ranking as a tool for editorial discovery. [Source 1](https://github.com/rom1504/clip-retrieval/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/rom1504/clip-retrieval)
- [Documentation](https://github.com/rom1504/clip-retrieval/blob/main/README.md)

## Machine Learning for Kids

Creative learning & authoring · Computational art & creative coding · Games & production pipelines

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Train a small example classifier and use it to control a Scratch story or interactive classroom sketch.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/IBM/taxinomitis/blob/master/LICENSE)
- **Creative results · documented:** The source describes the classroom workflow and links the author’s site and worksheets. A small two-class project lets a learner inspect where their own examples affect behavior. [Source](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source](https://machinelearningforkids.co.uk/) [Source](https://machinelearningforkids.co.uk/#!/worksheets)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source](https://machinelearningforkids.co.uk/) [Source](https://machinelearningforkids.co.uk/#!/worksheets)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Apache-2.0 covers the software. Scratch, datasets, published worksheets and training services have their own terms. Model access and instance resources depend on the chosen author site or deployment. Review provider conditions for the selected task. [Source](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source](https://machinelearningforkids.co.uk/) [Source](https://machinelearningforkids.co.uk/#!/worksheets)

Classroom examples establish a learning exercise. Use age-appropriate and permitted data, and discuss false predictions before making a game rule depend on them. Source and documentation review.

### How it uses AI

Machine Learning for Kids exposes training and prediction controls for learners and connects the trained model to Scratch blocks for creative programming. [Source](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source](https://machinelearningforkids.co.uk/) [Source](https://machinelearningforkids.co.uk/#!/worksheets)

### Introduction

Machine Learning for Kids exposes training and prediction controls for learners and connects the trained model to Scratch blocks for creative programming. [Source 1](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source 2](https://machinelearningforkids.co.uk/) [Source 3](https://machinelearningforkids.co.uk/#!/worksheets)

### What it is good for

Train a small example classifier and use it to control a Scratch story or interactive classroom sketch. [Source 1](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source 2](https://machinelearningforkids.co.uk/) [Source 3](https://machinelearningforkids.co.uk/#!/worksheets)

### Demo & examples

The source describes the classroom workflow and links the author’s site and worksheets. A small two-class project lets a learner inspect where their own examples affect behavior. [Source 1](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source 2](https://machinelearningforkids.co.uk/) [Source 3](https://machinelearningforkids.co.uk/#!/worksheets)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source 2](https://machinelearningforkids.co.uk/) [Source 3](https://machinelearningforkids.co.uk/#!/worksheets)

1. Open the author site and select a documented learning project and compatible Scratch workflow.
2. Confirm account or class access and the relevant example data before using learner media.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source 2](https://machinelearningforkids.co.uk/) [Source 3](https://machinelearningforkids.co.uk/#!/worksheets)

1. Define two simple classes and collect a few consented or synthetic examples.
2. Train the model and try unfamiliar examples before wiring predictions to a character or scene.
3. Compare predictions and in-project behavior, then adjust the examples and retest.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source 2](https://machinelearningforkids.co.uk/) [Source 3](https://machinelearningforkids.co.uk/#!/worksheets)

- **Hardware:** The author focuses on a browser learning workflow. The sources do not specify one system minimum for every training task.
- **Software:** Supported browser, the current author site or compatible deployment, and its Scratch integration. Review the chosen task’s training backend separately.
- **Platforms:** The described workflow is browser-based. Confirm school or device restrictions and planned input capabilities.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/IBM/taxinomitis/blob/master/LICENSE) [Source 2](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source 3](https://machinelearningforkids.co.uk/) [Source 4](https://machinelearningforkids.co.uk/#!/worksheets)

- **Code:** Apache-2.0
- **Weights:** Apache-2.0 covers the software. Scratch, datasets, published worksheets and training services have their own terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Model access and instance resources depend on the chosen author site or deployment. Review provider conditions for the selected task.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source 2](https://machinelearningforkids.co.uk/) [Source 3](https://machinelearningforkids.co.uk/#!/worksheets)

### Limitations

Classroom examples establish a learning exercise. Use age-appropriate and permitted data, and discuss false predictions before making a game rule depend on them. [Source 1](https://github.com/IBM/taxinomitis/blob/master/README.md) [Source 2](https://machinelearningforkids.co.uk/) [Source 3](https://machinelearningforkids.co.uk/#!/worksheets)

### Get the tool

- [Repository](https://github.com/IBM/taxinomitis)
- [Documentation](https://github.com/IBM/taxinomitis/blob/master/README.md)

## MediaPipe Tasks

Physical, robotic & kinetic installations · Interactive, immersive & live media · WebXR, VR & AR · Mobile, edge & on-device creation

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Connect tracked hand or body coordinates to an interactive visual or XR control prototype.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete Apache 2.0 grant and the separate permissive Lucent notice for the named UTF utility files. The scoped MediaPipe Tasks software and the model artifacts have separate licensing boundaries. [Source](https://github.com/google-ai-edge/mediapipe/blob/master/LICENSE)
- **Creative results · documented:** Official developer pages show model-driven camera and image examples, including cross-platform samples and a specific Web pose guide. [Source](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source](https://developers.google.com/edge/mediapipe/demos) [Source](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source](https://developers.google.com/edge/mediapipe/demos) [Source](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/google-ai-edge/mediapipe/releases/tag/v1.2.3)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Apache-2.0 applies to the reviewed core code. The selected model, sample media and any receiving host use separate terms. The scoped path uses device resources. Some sample builds fetch model assets on first setup. [Source](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source](https://developers.google.com/edge/mediapipe/demos) [Source](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)

Occlusion, camera position and motion can produce missing or unstable coordinates. Review accuracy for the intended movement and exhibit conditions. Source and documentation review.

### How it uses AI

MediaPipe Tasks exposes on-device learned landmark and segmentation inference for images and live streams. Its APIs let a creator map tracked positions to a custom scene or graphics patch. [Source](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source](https://developers.google.com/edge/mediapipe/demos) [Source](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)

### Introduction

MediaPipe Tasks exposes on-device learned landmark and segmentation inference for images and live streams. Its APIs let a creator map tracked positions to a custom scene or graphics patch. [Source 1](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source 2](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source 3](https://developers.google.com/edge/mediapipe/demos) [Source 4](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)

### What it is good for

Connect tracked hand or body coordinates to an interactive visual or XR control prototype. [Source 1](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source 2](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source 3](https://developers.google.com/edge/mediapipe/demos) [Source 4](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)

### Demo & examples

Official developer pages show model-driven camera and image examples, including cross-platform samples and a specific Web pose guide. [Source 1](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source 2](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source 3](https://developers.google.com/edge/mediapipe/demos) [Source 4](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source 2](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source 3](https://developers.google.com/edge/mediapipe/demos) [Source 4](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)

1. Choose one documented Tasks runtime such as Python or Web and the matching pose/hand model artifact.
2. Read the official example for that model and prepare a supported camera or a permissioned video reference.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source 2](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source 3](https://developers.google.com/edge/mediapipe/demos) [Source 4](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)

1. Run the documented landmark workflow in the target app and select a small set of points.
2. Map one stable landmark or gesture to a visual control and log the threshold behavior.
3. Rehearse with the target lighting, camera distance and participants before showing the interaction.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source 2](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source 3](https://developers.google.com/edge/mediapipe/demos) [Source 4](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)

- **Hardware:** Resource needs depend on the model, input resolution and delegate. The platform guides do not establish a universal hardware minimum.
- **Software:** Supported MediaPipe Tasks runtime and matching separately published model file. Creative deployment also needs the chosen graphics or XR application.
- **Platforms:** Official examples cover Python, web, Android and iOS routes among others. Confirm availability of the exact model task and delegate on the deployment device.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/google-ai-edge/mediapipe/blob/master/LICENSE) [Source 2](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source 3](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source 4](https://developers.google.com/edge/mediapipe/demos) [Source 5](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)

- **Code:** Apache-2.0
- **Weights:** Apache-2.0 applies to the reviewed core code. The selected model, sample media and any receiving host use separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The scoped path uses device resources. Some sample builds fetch model assets on first setup.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source 2](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source 3](https://developers.google.com/edge/mediapipe/demos) [Source 4](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)

### Limitations

Occlusion, camera position and motion can produce missing or unstable coordinates. Review accuracy for the intended movement and exhibit conditions. [Source 1](https://github.com/google-ai-edge/mediapipe/blob/master/README.md) [Source 2](https://developers.google.com/edge/mediapipe/solutions/setup_python) [Source 3](https://developers.google.com/edge/mediapipe/demos) [Source 4](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker/web_js)

### Get the tool

- [Repository](https://github.com/google-ai-edge/mediapipe)
- [Documentation](https://github.com/google-ai-edge/mediapipe/blob/master/README.md)

## Pixcull

Model-assisted photo selection and media asset retrieval · Photography, restoration & color

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prioritize a photo shoot by reviewing six scored attributes and passing tentative picks to an editor as XMP.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ChrisChen667788/pixcull/blob/main/LICENSE)
- **Creative results · documented:** The maintainer documents a six-axis example and a specific aesthetic-score regression in installations before 3.94.1. The current guide explains recovery for affected shoots. [Source](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/ChrisChen667788/pixcull/releases/tag/v3.95.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Application MIT terms are separate from weights, assessment-model sources and host applications. The local route uses machine resources and weight downloads. Any separate provider or catalog software has its own cost. [Source](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)

Aesthetic ranking depends on the task and training. Check confusing similar frames, deliberate technical imperfections and sidecar compatibility. Source and documentation review.

### How it uses AI

Pixcull uses learned image evaluation and separately defined photographic criteria. It records per-axis rationales and writes sidecars for photographic handoff. [Source](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)

### Introduction

Pixcull uses learned image evaluation and separately defined photographic criteria. It records per-axis rationales and writes sidecars for photographic handoff. [Source 1](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)

### What it is good for

Prioritize a photo shoot by reviewing six scored attributes and passing tentative picks to an editor as XMP. [Source 1](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)

### Demo & examples

The maintainer documents a six-axis example and a specific aesthetic-score regression in installations before 3.94.1. The current guide explains recovery for affected shoots. [Source 1](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)

1. Use the documented PyPI release and the supported Python version.
2. Select the project’s local scoring route and review available model assets and release requirements.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)

1. Score a representative burst in a working copy and inspect each axis against a human review.
2. Export XMP and confirm grades and labels in the intended catalog.
3. Preserve the original files and check whether an older scoring run needs repeating.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)

- **Hardware:** The docs focus on Apple Silicon and describe per-model requirements rather than a universal minimum.
- **Software:** Documented Python 3.11–3.13 and Pixcull. The latest source recommends 3.94.1 for the fixed aesthetic axis. Confirm selected weight files and editing software.
- **Platforms:** The current primary path targets Apple Silicon macOS. Verify alternate operating systems from their own reported compatibility.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/ChrisChen667788/pixcull/blob/main/LICENSE) [Source 2](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)

- **Code:** MIT
- **Weights:** Application MIT terms are separate from weights, assessment-model sources and host applications.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The local route uses machine resources and weight downloads. Any separate provider or catalog software has its own cost.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)

### Limitations

Aesthetic ranking depends on the task and training. Check confusing similar frames, deliberate technical imperfections and sidecar compatibility. [Source 1](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/ChrisChen667788/pixcull)
- [Documentation](https://github.com/ChrisChen667788/pixcull/blob/main/README.md)

## Whittle

Model-assisted photo selection and media asset retrieval · Photography, restoration & color

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Compare near-identical camera bursts and make human-reviewed picks from an Apple Photos library.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/surendranb/whittle/blob/main/LICENSE)
- **Creative results · documented:** The author documents a burst review and model/backend comparisons. The current release is not notarized and has exact macOS and architecture requirements. [Source](https://github.com/surendranb/whittle/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/surendranb/whittle/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/surendranb/whittle/releases/tag/v0.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Vision models and app distribution have separate terms. Hosted providers are optional and have distinct privacy and cost conditions. Local models use local compute. Choosing external inference introduces its own account, terms and charges. [Source](https://github.com/surendranb/whittle/blob/main/README.md)

Selecting an aesthetically useful frame still needs a human decision. The published app allows deletion after macOS confirmation, so check picks carefully. Source and documentation review.

### How it uses AI

Whittle groups related photographs and uses measurements plus a selected vision model to rank candidates. The documented local route connects to an LM Studio vision model. [Source](https://github.com/surendranb/whittle/blob/main/README.md)

### Introduction

Whittle groups related photographs and uses measurements plus a selected vision model to rank candidates. The documented local route connects to an LM Studio vision model. [Source 1](https://github.com/surendranb/whittle/blob/main/README.md)

### What it is good for

Compare near-identical camera bursts and make human-reviewed picks from an Apple Photos library. [Source 1](https://github.com/surendranb/whittle/blob/main/README.md)

### Demo & examples

The author documents a burst review and model/backend comparisons. The current release is not notarized and has exact macOS and architecture requirements. [Source 1](https://github.com/surendranb/whittle/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/surendranb/whittle/blob/main/README.md)

1. Read the official 0.1.0 distribution notes and set up Apple Photos access on the supported Mac.
2. Select the documented local vision backend and one observation-scale model. Verify access boundaries if opting into a hosted backend.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/surendranb/whittle/blob/main/README.md)

1. Open a small set of similar shots and examine the technical observations and model rationale.
2. Compare top picks to the human edit, including expression and intended motion.
3. Keep the review reversible by leaving file deletion decisions for a separate manual pass.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/surendranb/whittle/blob/main/README.md)

- **Hardware:** Apple Silicon hardware is documented. The selected vision model determines memory and storage needs.
- **Software:** macOS 14+, Apple Photos and the chosen backend. Some submitted measurements use newer OS features.
- **Platforms:** Apple Silicon Mac only in the reviewed instructions.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/surendranb/whittle/blob/main/LICENSE) [Source 2](https://github.com/surendranb/whittle/blob/main/README.md)

- **Code:** MIT
- **Weights:** Vision models and app distribution have separate terms. Hosted providers are optional and have distinct privacy and cost conditions.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local models use local compute. Choosing external inference introduces its own account, terms and charges.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/surendranb/whittle/blob/main/README.md)

### Limitations

Selecting an aesthetically useful frame still needs a human decision. The published app allows deletion after macOS confirmation, so check picks carefully. [Source 1](https://github.com/surendranb/whittle/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/surendranb/whittle)
- [Documentation](https://github.com/surendranb/whittle/blob/main/README.md)

## Scelta

Model-assisted photo selection and media asset retrieval · Photography, restoration & color

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Review paired RAW and JPEG versions together and export a reversible first-pass selection with associated sidecars.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU grant and compared its operative terms, warranty, liability and standard application appendix to the retained reference. Separate weights, media, plug-ins and services may have their own terms. [Source](https://github.com/takasurazeem/scelta/blob/main/LICENSE)
- **Creative results · documented:** The maintainer documents the native SwiftUI workflow and a separate Tauri implementation with export and paired-file behavior. [Source](https://github.com/takasurazeem/scelta/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/takasurazeem/scelta/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Review released model and media tags independently of the GNU software license. Local processing uses compute and disk. The documented scoped selection route has no per-image service fee. [Source](https://github.com/takasurazeem/scelta/blob/main/README.md)

Inspect paired assets, restore behavior and sidecar compatibility before using a new tool on an original shoot. Source and documentation review.

### How it uses AI

The documented desktop workstation pairs RAW/JPEG captures and uses learned inference for visual tagging or face grouping alongside technical quality scores. [Source](https://github.com/takasurazeem/scelta/blob/main/README.md)

### Introduction

The documented desktop workstation pairs RAW/JPEG captures and uses learned inference for visual tagging or face grouping alongside technical quality scores. [Source 1](https://github.com/takasurazeem/scelta/blob/main/README.md)

### What it is good for

Review paired RAW and JPEG versions together and export a reversible first-pass selection with associated sidecars. [Source 1](https://github.com/takasurazeem/scelta/blob/main/README.md)

### Demo & examples

The maintainer documents the native SwiftUI workflow and a separate Tauri implementation with export and paired-file behavior. [Source 1](https://github.com/takasurazeem/scelta/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/takasurazeem/scelta/blob/main/README.md)

1. Choose the native or cross-platform route described in the project and verify the corresponding build requirements.
2. Open a copy of one shoot and use the bundled or documented model setup for the selected route.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/takasurazeem/scelta/blob/main/README.md)

1. Check RAW/JPEG pairs, clusters and technical hints in a small batch.
2. Review model tags and grouping, then set keep/review labels manually.
3. Export or move a tested set with the associated XMP files preserved.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/takasurazeem/scelta/blob/main/README.md)

- **Hardware:** The native release notes specify macOS 26 and the selected runtime affects compute. The source does not establish a common RAM minimum.
- **Software:** Native SwiftUI app on its target or the Tauri/ONNX path with documented package and model dependencies.
- **Platforms:** Native macOS 26+. Cross-platform Tauri routes are documented for macOS, Windows and Linux, with feature parity still tracked.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/takasurazeem/scelta/blob/main/LICENSE) [Source 2](https://github.com/takasurazeem/scelta/blob/main/README.md)

- **Code:** GPL-3.0-or-later
- **Weights:** Review released model and media tags independently of the GNU software license.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local processing uses compute and disk. The documented scoped selection route has no per-image service fee.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/takasurazeem/scelta/blob/main/README.md)

### Limitations

Inspect paired assets, restore behavior and sidecar compatibility before using a new tool on an original shoot. [Source 1](https://github.com/takasurazeem/scelta/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/takasurazeem/scelta)
- [Documentation](https://github.com/takasurazeem/scelta/blob/main/README.md)

## Picturesque

Model-assisted photo selection and media asset retrieval · Photography, restoration & color

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Group bursts and evaluate suggested keepers before handing a selection to a photo catalog.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU grant and compared its operative terms, warranty, liability and standard application appendix to the retained reference. Separate weights, media, plug-ins and services may have their own terms. [Source](https://github.com/denyszorinets/picturesque/blob/main/LICENSE)
- **Creative results · documented:** The project explains burst clustering and XMP interoperability. Its model-assisted attributes can be compared with ordinary focus and exposure signals. [Source](https://github.com/denyszorinets/picturesque/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/denyszorinets/picturesque/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/denyszorinets/picturesque/releases/tag/v0.2.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The source declares GPL-3.0-or-later. Model artifacts and third-party tools use their separately published terms. Culling uses local machine resources and optional model downloads. [Source](https://github.com/denyszorinets/picturesque/blob/main/README.md)

The scoring workflow may penalize intentional blur or nonstandard exposures. Preserve a manually reviewed selection and source files. Source and documentation review.

### How it uses AI

Picturesque combines technical photo measures with optional learned aesthetic and closed-eye signals to help rank similar shots. [Source](https://github.com/denyszorinets/picturesque/blob/main/README.md)

### Introduction

Picturesque combines technical photo measures with optional learned aesthetic and closed-eye signals to help rank similar shots. [Source 1](https://github.com/denyszorinets/picturesque/blob/main/README.md)

### What it is good for

Group bursts and evaluate suggested keepers before handing a selection to a photo catalog. [Source 1](https://github.com/denyszorinets/picturesque/blob/main/README.md)

### Demo & examples

The project explains burst clustering and XMP interoperability. Its model-assisted attributes can be compared with ordinary focus and exposure signals. [Source 1](https://github.com/denyszorinets/picturesque/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/denyszorinets/picturesque/blob/main/README.md)

1. Read the platform build or source packaging guide from the official project.
2. Select the documented model options and start on a small copy of a shoot.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/denyszorinets/picturesque/blob/main/README.md)

1. Review groups and compare a suggested sharp frame to the intended best expression or motion.
2. Write XMP for a handful of reviewed decisions.
3. Check import, labels and ratings in the receiving editor before applying to a library.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/denyszorinets/picturesque/blob/main/README.md)

- **Hardware:** The selected scoring options govern compute usage. Model and device-specific memory minima are not documented in the reviewed source.
- **Software:** Project deployment and optional learned scoring components. The guide identifies darktable or compatible XMP workflows for handoff.
- **Platforms:** The project documents Linux, Windows and macOS as targets. Verify the current package or source route for your architecture.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/denyszorinets/picturesque/blob/main/LICENSE) [Source 2](https://github.com/denyszorinets/picturesque/blob/main/README.md)

- **Code:** GPL-3.0-or-later
- **Weights:** The source declares GPL-3.0-or-later. Model artifacts and third-party tools use their separately published terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Culling uses local machine resources and optional model downloads.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/denyszorinets/picturesque/blob/main/README.md)

### Limitations

The scoring workflow may penalize intentional blur or nonstandard exposures. Preserve a manually reviewed selection and source files. [Source 1](https://github.com/denyszorinets/picturesque/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/denyszorinets/picturesque)
- [Documentation](https://github.com/denyszorinets/picturesque/blob/main/README.md)

## LensPilot

Model-assisted photo selection and media asset retrieval · Photography, restoration & color

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Review a camera-card import with learned triage, then confirm culling labels and an editable photographic handoff.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU grant and compared its operative terms, warranty, liability and standard application appendix to the retained reference. Separate weights, media, plug-ins and services may have their own terms. [Source](https://github.com/Dongwu259/lenspilot/blob/main/LICENSE)
- **Creative results · documented:** The current Chinese README describes import, learned selection, nondestructive color editing, export and optional delivery as separate states. [Source](https://github.com/Dongwu259/lenspilot/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Dongwu259/lenspilot/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Dongwu259/lenspilot/releases/tag/v0.9.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Software is GPL-3.0-or-later. The author declares separately published CC BY-NC 4.0 terms for model weights and a separate commercial permission route. Local processing uses machine resources. Commercial weight access and optional cloud delivery have separate terms. [Source](https://github.com/Dongwu259/lenspilot/blob/main/README.md)

Plan model eligibility before using scores in commercial work. Human selection and sidecar validation remain necessary. Source and documentation review.

### How it uses AI

LensPilot uses model scores for aesthetics, blur, eye state and visual similarity. The Electron/Python workflow offers CPU ONNX and GPU processing routes. [Source](https://github.com/Dongwu259/lenspilot/blob/main/README.md)

### Introduction

LensPilot uses model scores for aesthetics, blur, eye state and visual similarity. The Electron/Python workflow offers CPU ONNX and GPU processing routes. [Source 1](https://github.com/Dongwu259/lenspilot/blob/main/README.md)

### What it is good for

Review a camera-card import with learned triage, then confirm culling labels and an editable photographic handoff. [Source 1](https://github.com/Dongwu259/lenspilot/blob/main/README.md)

### Demo & examples

The current Chinese README describes import, learned selection, nondestructive color editing, export and optional delivery as separate states. [Source 1](https://github.com/Dongwu259/lenspilot/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Dongwu259/lenspilot/blob/main/README.md)

1. Use the documented CPU or GPU backend and the corresponding desktop build.
2. Check the complete weight terms before enabling culling, especially for paid work.
3. Start with a small copy and confirm the optional cloud settings.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Dongwu259/lenspilot/blob/main/README.md)

1. Ingest a short burst and review the model scores and decision cues before choosing keepers.
2. Test color/edit behavior on one copy and compare generated XMP with your existing catalog.
3. Export a proof and inspect files before using the optional delivery route.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Dongwu259/lenspilot/blob/main/README.md)

- **Hardware:** The Python dependency sets are sized separately in the docs. Actual model and system resource requirements vary by backend.
- **Software:** Electron front end and Python backend with the documented ONNX or PyTorch dependencies. The selected model artifacts are separate.
- **Platforms:** The repository describes Windows, macOS and Linux sources, with Windows CPU/GPU and macOS CPU/MPS build routes.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Dongwu259/lenspilot/blob/main/LICENSE) [Source 2](https://github.com/Dongwu259/lenspilot/blob/main/README.md)

- **Code:** GPL-3.0-or-later
- **Weights:** Software is GPL-3.0-or-later. The author declares separately published CC BY-NC 4.0 terms for model weights and a separate commercial permission route.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local processing uses machine resources. Commercial weight access and optional cloud delivery have separate terms.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Dongwu259/lenspilot/blob/main/README.md)

### Limitations

Plan model eligibility before using scores in commercial work. Human selection and sidecar validation remain necessary. [Source 1](https://github.com/Dongwu259/lenspilot/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Dongwu259/lenspilot)
- [Documentation](https://github.com/Dongwu259/lenspilot/blob/main/README.md)

## subsync

Word alignment, lyric timing and translated speech for picture · Editing, captions & post-production · Video, animation & film

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Draft timed Korean subtitle cues and check their alignment against dialogue.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/haysung1191-eng/subsync/blob/main/LICENSE)
- **Creative results · documented:** The README explains the project’s focus on spoken cue timing and shows a debug JSON and SRT route. It distinguishes onset estimates from less reliable end timings. [Source](https://github.com/haysung1191-eng/subsync/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/haysung1191-eng/subsync/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT code grant is separate from the Whisper and wav2vec2 checkpoints and training terms. Local processing uses compute and downloads. Any optional downstream language-model editing has separate terms. [Source](https://github.com/haysung1191-eng/subsync/blob/main/README.md)

CTC end times may need manual correction. Check short pauses, music and proper nouns in the intended subtitle style. Source and documentation review.

### How it uses AI

The project combines Whisper transcription with a Korean wav2vec2 forced-alignment route. It applies cue splitting and timing logic before writing SRT. [Source](https://github.com/haysung1191-eng/subsync/blob/main/README.md)

### Introduction

The project combines Whisper transcription with a Korean wav2vec2 forced-alignment route. It applies cue splitting and timing logic before writing SRT. [Source 1](https://github.com/haysung1191-eng/subsync/blob/main/README.md)

### What it is good for

Draft timed Korean subtitle cues and check their alignment against dialogue. [Source 1](https://github.com/haysung1191-eng/subsync/blob/main/README.md)

### Demo & examples

The README explains the project’s focus on spoken cue timing and shows a debug JSON and SRT route. It distinguishes onset estimates from less reliable end timings. [Source 1](https://github.com/haysung1191-eng/subsync/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/haysung1191-eng/subsync/blob/main/README.md)

1. Use the project’s Windows Python 3.10 instructions with FFmpeg and FFprobe in PATH.
2. Set up the documented alignment dependency versions and CPU build when using the specified mixed Windows route.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/haysung1191-eng/subsync/blob/main/README.md)

1. Transcribe and align one short Korean dialogue excerpt.
2. Inspect the debug timeline and correct text and cue boundaries.
3. Import the resulting SRT and check actual onset and end around cut points.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/haysung1191-eng/subsync/blob/main/README.md)

- **Hardware:** GPU speech inference and CPU alignment have distinct requirements. A universal memory minimum is unspecified.
- **Software:** Python 3.10, FFmpeg/FFprobe and the selected Whisper and Korean alignment components. The documented Windows setup distinguishes CTranslate2 and CPU PyTorch.
- **Platforms:** The primary instructions describe Windows. The other-platform audio and model route remains to be checked.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/haysung1191-eng/subsync/blob/main/LICENSE) [Source 2](https://github.com/haysung1191-eng/subsync/blob/main/README.md)

- **Code:** MIT
- **Weights:** The MIT code grant is separate from the Whisper and wav2vec2 checkpoints and training terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local processing uses compute and downloads. Any optional downstream language-model editing has separate terms.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/haysung1191-eng/subsync/blob/main/README.md)

### Limitations

CTC end times may need manual correction. Check short pauses, music and proper nouns in the intended subtitle style. [Source 1](https://github.com/haysung1191-eng/subsync/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/haysung1191-eng/subsync)
- [Documentation](https://github.com/haysung1191-eng/subsync/blob/main/README.md)

## Segmentwright

Word alignment, lyric timing and translated speech for picture · Editing, captions & post-production

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Create editable subtitle cues from an existing interview transcript and align them to the corresponding audio.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/oukeidos/segmentwright/blob/main/LICENSE)
- **Creative results · documented:** The source documents the project’s local model resegmentation path, supported transcript inputs and troubleshooting for the alignment stage. [Source](https://github.com/oukeidos/segmentwright/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/oukeidos/segmentwright/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Review the selected resegmentation model, aligner and any provider-backed input terms separately from MIT code. A local source-alignment route uses local compute and model transfer. Optional hosted transcript generation has provider costs. [Source](https://github.com/oukeidos/segmentwright/blob/main/README.md)

Short overlapping utterances and line segmentation need manual inspection. Keep the original transcript as an editable reference. Source and documentation review.

### How it uses AI

A local language model can resegment transcript text before an acoustic alignment stage assigns timestamps and writes SRT. [Source](https://github.com/oukeidos/segmentwright/blob/main/README.md)

### Introduction

A local language model can resegment transcript text before an acoustic alignment stage assigns timestamps and writes SRT. [Source 1](https://github.com/oukeidos/segmentwright/blob/main/README.md)

### What it is good for

Create editable subtitle cues from an existing interview transcript and align them to the corresponding audio. [Source 1](https://github.com/oukeidos/segmentwright/blob/main/README.md)

### Demo & examples

The source documents the project’s local model resegmentation path, supported transcript inputs and troubleshooting for the alignment stage. [Source 1](https://github.com/oukeidos/segmentwright/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/oukeidos/segmentwright/blob/main/README.md)

1. Prepare the documented Python 3.12/uv environment and FFmpeg with FFprobe.
2. Set up the chosen local Ollama model when using resegmentation, and supply the selected alignment artifacts.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/oukeidos/segmentwright/blob/main/README.md)

1. Use a small scripted clip and an already corrected transcript.
2. Compare original and regrouped lines, then align the reviewed text.
3. Export SRT and inspect timing and line breaks in the destination editor.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/oukeidos/segmentwright/blob/main/README.md)

- **Hardware:** The project recommends bounded chunk sizes based on the chosen alignment hardware. A universal RAM or VRAM requirement is unspecified.
- **Software:** Python 3.12, uv and FFmpeg/FFprobe. Selected local model and alignment backends have distinct prerequisites.
- **Platforms:** The README contains macOS/Linux and Windows PowerShell routes. Actual alignment acceleration is device-specific.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/oukeidos/segmentwright/blob/main/LICENSE) [Source 2](https://github.com/oukeidos/segmentwright/blob/main/README.md)

- **Code:** MIT
- **Weights:** Review the selected resegmentation model, aligner and any provider-backed input terms separately from MIT code.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** A local source-alignment route uses local compute and model transfer. Optional hosted transcript generation has provider costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/oukeidos/segmentwright/blob/main/README.md)

### Limitations

Short overlapping utterances and line segmentation need manual inspection. Keep the original transcript as an editable reference. [Source 1](https://github.com/oukeidos/segmentwright/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/oukeidos/segmentwright)
- [Documentation](https://github.com/oukeidos/segmentwright/blob/main/README.md)

## MLX ASR Pipeline

Word alignment, lyric timing and translated speech for picture · Editing, captions & post-production · Mobile, edge & on-device creation

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Produce a word-aligned subtitle draft from an authorized local media file on Apple Silicon.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/LICENSE)
- **Creative results · documented:** The Chinese documentation identifies the exact default ASR and alignment model choices and describes resumable local SRT generation. [Source](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/taitide-labs/mlx-asr-pipeline/releases/tag/v0.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Check the two separately released weights and exact developer terms. The scoped local-file workflow uses no browser-session helper. Local runtime uses machine resources and initial model transfer. [Source](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

Inspect long-file stitching and cue placement against edited audio. Scope covers authorized local files only. Source and documentation review.

### How it uses AI

The Apple Silicon pipeline combines an MLX Qwen speech-recognition checkpoint and a Qwen forced aligner. It segments long files at silence and checkpoints its subtitle output. [Source](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

### Introduction

The Apple Silicon pipeline combines an MLX Qwen speech-recognition checkpoint and a Qwen forced aligner. It segments long files at silence and checkpoints its subtitle output. [Source 1](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source 2](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

### What it is good for

Produce a word-aligned subtitle draft from an authorized local media file on Apple Silicon. [Source 1](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source 2](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

### Demo & examples

The Chinese documentation identifies the exact default ASR and alignment model choices and describes resumable local SRT generation. [Source 1](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source 2](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source 2](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

1. Use the documented Apple Silicon, mise, uv and FFmpeg prerequisites.
2. Prepare the local transcription environment and review the two named model releases.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source 2](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

1. Run the local-file workflow on one speech excerpt and inspect its generated SRT.
2. Compare words, timing and silence boundaries against the audible dialogue.
3. Keep the checkpoint and editable transcript while refining the project.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source 2](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

- **Hardware:** Apple Silicon is specified. The selected default quantized ASR and alignment combination governs model storage and runtime usage.
- **Software:** macOS with the named MLX-compatible tools, FFmpeg and separately published Qwen checkpoints.
- **Platforms:** Apple Silicon Mac is the documented native scope.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/LICENSE) [Source 2](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source 3](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

- **Code:** MIT
- **Weights:** Check the two separately released weights and exact developer terms. The scoped local-file workflow uses no browser-session helper.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local runtime uses machine resources and initial model transfer.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source 2](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

### Limitations

Inspect long-file stitching and cue placement against edited audio. Scope covers authorized local files only. [Source 1](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md) [Source 2](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

### Get the tool

- [Repository](https://github.com/taitide-labs/mlx-asr-pipeline)
- [Documentation](https://github.com/taitide-labs/mlx-asr-pipeline/blob/main/README.md)

## OBS Real-Time Transcription

Accessible live captions and signed media · Accessible media & assistive creation · Performance, projection & stage media

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Generate draft local captions for a rehearsal microphone channel inside OBS Studio.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU grant and compared its operative terms, warranty, liability and standard application appendix to the retained reference. Separate weights, media, plug-ins and services may have their own terms. [Source](https://github.com/thomaselder/obs-realtime-transcription/blob/main/LICENSE)
- **Creative results · documented:** The maintainer lists a versioned Windows installer and a separately documented manual route and models. Test a short rehearsal for timing and transcription quality. [Source](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/thomaselder/obs-realtime-transcription/releases/tag/v0.4.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Software uses the repository’s full GNU license. Review the selected Whisper model and OBS distribution terms separately. Local captioning uses device compute and, where needed, a model download. [Source](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)

Built-in English Tiny scope and live caption timing need a human rehearsal. Review caption quality and accessibility with representative speakers. Source and documentation review.

### How it uses AI

The native audio-filter source uses whisper.cpp to infer speech on a selected input, update an OBS text source and optionally write a timestamp log. [Source](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)

### Introduction

The native audio-filter source uses whisper.cpp to infer speech on a selected input, update an OBS text source and optionally write a timestamp log. [Source 1](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)

### What it is good for

Generate draft local captions for a rehearsal microphone channel inside OBS Studio. [Source 1](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)

### Demo & examples

The maintainer lists a versioned Windows installer and a separately documented manual route and models. Test a short rehearsal for timing and transcription quality. [Source 1](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)

1. Check the official 0.4.0 release for the required x64 OBS package and bundled Tiny English model.
2. Use the documented manual or normal installer route appropriate to the OBS installation.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)

1. Add the filter to the intended mic and direct output to a separate OBS text source.
2. Run a short speech-and-silence rehearsal and review names, timing and scroll behavior.
3. Check any transcript file location and retention before recording a show.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)

- **Hardware:** Windows x64 and local model inference are documented. A specific minimum memory or caption latency is unspecified.
- **Software:** Compatible OBS Studio and whisper.cpp components. The packaged Windows route includes the identified English model.
- **Platforms:** Windows 10/11 x64 for the documented official package. Other platforms require separate package evidence.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/thomaselder/obs-realtime-transcription/blob/main/LICENSE) [Source 2](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)

- **Code:** GPL-3.0
- **Weights:** Software uses the repository’s full GNU license. Review the selected Whisper model and OBS distribution terms separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local captioning uses device compute and, where needed, a model download.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)

### Limitations

Built-in English Tiny scope and live caption timing need a human rehearsal. Review caption quality and accessibility with representative speakers. [Source 1](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/thomaselder/obs-realtime-transcription)
- [Documentation](https://github.com/thomaselder/obs-realtime-transcription/blob/main/README.md)

## digiKam

Photography, restoration & color · Model-assisted photo selection and media asset retrieval · Archives, media restoration & collections

First Scout profile, with a current 9.2.0 distribution check and a scoped AI-assisted culling workflow.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Review a batch of photographs and produce a reversible first-pass set of picks using the learned Image Quality Scan.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete tagged GNU GPL version 2 text, including redistribution and corresponding-source terms, warranty and application guidance. The top-level COPYING reference and KDE application record specify GPL-2.0-or-later. Review separately noticed components and the downloadable inference model on their own terms. [Source](https://invent.kde.org/graphics/digikam/-/raw/v9.2.0/LICENSES/GPL-2.0-or-later.txt)
- **Creative results · documented:** The manual shows the Labels View controls and pick conditions. The current stable download directory lists 9.2.0 packages and source. [Source](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source](https://download.kde.org/stable/digikam/9.2.0/) [Source](https://docs.digikam.org/en/getting_started/installation.html) [Source](https://apps.kde.org/digikam/)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source](https://download.kde.org/stable/digikam/9.2.0/) [Source](https://docs.digikam.org/en/getting_started/installation.html) [Source](https://apps.kde.org/digikam/)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://download.kde.org/stable/digikam/9.2.0/)
- **Independent use · unknown:** Independent first-hand use of the assessed creative workflow was not established.
- **Models, services and costs · documented:** The program’s GPL terms do not establish the downloaded model’s redistribution terms. The cited guide documents model acquisition and use. The local sorting route uses workstation resources and initial model transfer. No hosted inference is required by the documented workflow. [Source](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source](https://download.kde.org/stable/digikam/9.2.0/) [Source](https://docs.digikam.org/en/getting_started/installation.html) [Source](https://apps.kde.org/digikam/)

An aesthetic score can misread deliberate blur, high grain, unusual light or compositional intent. Keep proven originals and use pick labels as an editable triage aid. Source and documentation review.

### How it uses AI

digiKam’s Labels View uses a downloaded aesthetic model to estimate image quality and assign accepted, pending or rejected pick labels. These labels organize the next human selection pass. [Source](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source](https://download.kde.org/stable/digikam/9.2.0/) [Source](https://docs.digikam.org/en/getting_started/installation.html) [Source](https://apps.kde.org/digikam/)

### Introduction

digiKam’s Labels View uses a downloaded aesthetic model to estimate image quality and assign accepted, pending or rejected pick labels. These labels organize the next human selection pass. [Source 1](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source 2](https://download.kde.org/stable/digikam/9.2.0/) [Source 3](https://docs.digikam.org/en/getting_started/installation.html) [Source 4](https://apps.kde.org/digikam/)

### What it is good for

Review a batch of photographs and produce a reversible first-pass set of picks using the learned Image Quality Scan. [Source 1](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source 2](https://download.kde.org/stable/digikam/9.2.0/) [Source 3](https://docs.digikam.org/en/getting_started/installation.html) [Source 4](https://apps.kde.org/digikam/)

### Demo & examples

The manual shows the Labels View controls and pick conditions. The current stable download directory lists 9.2.0 packages and source. [Source 1](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source 2](https://download.kde.org/stable/digikam/9.2.0/) [Source 3](https://docs.digikam.org/en/getting_started/installation.html) [Source 4](https://apps.kde.org/digikam/)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source 2](https://download.kde.org/stable/digikam/9.2.0/) [Source 3](https://docs.digikam.org/en/getting_started/installation.html) [Source 4](https://apps.kde.org/digikam/)

1. Choose the 9.2.0 package for your platform from the official KDE directory and follow the installation manual.
2. Create a test album or use a small copy of a representative job.
3. Complete the documented binary model-data setup before selecting Detect Aesthetic Contents.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source 2](https://download.kde.org/stable/digikam/9.2.0/) [Source 3](https://docs.digikam.org/en/getting_started/installation.html) [Source 4](https://apps.kde.org/digikam/)

1. In Labels View, open Image Quality Scan and limit the search to your test album.
2. Choose the neural scoring engine and the pick labels to assign. Compare pending and accepted buckets against your edit criteria.
3. Manually check series, intentional blur and low-light frames before applying labels to a larger archive.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source 2](https://download.kde.org/stable/digikam/9.2.0/) [Source 3](https://docs.digikam.org/en/getting_started/installation.html) [Source 4](https://apps.kde.org/digikam/)

- **Hardware:** The installation guide recommends eight CPU cores and 16 GB RAM for AI features, with a compatible graphics stack. Separate catalog, preview and model storage needs depend on the collection.
- **Software:** digiKam 9.2.0 and the downloadable model data used by Detect Aesthetic Contents. Follow the applicable Qt6 package and image-library requirements.
- **Platforms:** The stable KDE directory lists Linux x86-64 AppImage, Windows x64 and Qt6 packages for Intel and Apple Silicon Macs. Check the official installation page for OS version requirements.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://invent.kde.org/graphics/digikam/-/raw/v9.2.0/LICENSES/GPL-2.0-or-later.txt) [Source 2](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source 3](https://download.kde.org/stable/digikam/9.2.0/) [Source 4](https://docs.digikam.org/en/getting_started/installation.html) [Source 5](https://apps.kde.org/digikam/)

- **Code:** GPL-2.0-or-later
- **Weights:** The program’s GPL terms do not establish the downloaded model’s redistribution terms. The cited guide documents model acquisition and use.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The local sorting route uses workstation resources and initial model transfer. No hosted inference is required by the documented workflow.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source 2](https://download.kde.org/stable/digikam/9.2.0/) [Source 3](https://docs.digikam.org/en/getting_started/installation.html) [Source 4](https://apps.kde.org/digikam/)

### Limitations

An aesthetic score can misread deliberate blur, high grain, unusual light or compositional intent. Keep proven originals and use pick labels as an editable triage aid. [Source 1](https://docs.digikam.org/en/left_sidebar/labels_view.html) [Source 2](https://download.kde.org/stable/digikam/9.2.0/) [Source 3](https://docs.digikam.org/en/getting_started/installation.html) [Source 4](https://apps.kde.org/digikam/)

### Get the tool

- [Repository](https://invent.kde.org/graphics/digikam)
- [Documentation](https://docs.digikam.org/en/left_sidebar/labels_view.html)

## Facet self-hosted photo culling

Photography, restoration & color · Model-assisted photo selection and media asset retrieval

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Set up an editable photo-culling gallery alongside an existing RAW workflow and pass reviewed ratings to a photo editor.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ncoevoet/facet/blob/master/LICENSE)
- **Creative results · documented:** The maintainer demonstrates rating and comparing photos in a browser gallery. The interoperability guide documents sidecar read and write, as well as a separate Lightroom plug-in workflow. [Source](https://github.com/ncoevoet/facet/blob/master/README.md) [Source](https://ncoevoet.github.io/facet/) [Source](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/ncoevoet/facet/blob/master/README.md) [Source](https://ncoevoet.github.io/facet/) [Source](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/ncoevoet/facet/releases/tag/v1.31.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT covers Facet’s own software. The maintainer flags noncommercial terms on some default scoring and face models and documents a commercial model selection mode. Verify exact artifacts and the use conditions independently. The reviewable gallery can run locally. Optional remote vision services, extra compute, and the receiving editor can have separate costs. [Source](https://github.com/ncoevoet/facet/blob/master/README.md) [Source](https://ncoevoet.github.io/facet/) [Source](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)

Aesthetic scores are approximate. Use human review on valuable shoots and select sidecar export when original files must stay untouched. Source and documentation review.

### How it uses AI

Facet runs model-based aesthetic, subject and face scoring and groups related frames. Its local gallery supports the review of proposed selections and direct adjustment of the scoring weights. [Source](https://github.com/ncoevoet/facet/blob/master/README.md) [Source](https://ncoevoet.github.io/facet/) [Source](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)

### Introduction

Facet runs model-based aesthetic, subject and face scoring and groups related frames. Its local gallery supports the review of proposed selections and direct adjustment of the scoring weights. [Source 1](https://github.com/ncoevoet/facet/blob/master/README.md) [Source 2](https://ncoevoet.github.io/facet/) [Source 3](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source 4](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)

### What it is good for

Set up an editable photo-culling gallery alongside an existing RAW workflow and pass reviewed ratings to a photo editor. [Source 1](https://github.com/ncoevoet/facet/blob/master/README.md) [Source 2](https://ncoevoet.github.io/facet/) [Source 3](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source 4](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)

### Demo & examples

The maintainer demonstrates rating and comparing photos in a browser gallery. The interoperability guide documents sidecar read and write, as well as a separate Lightroom plug-in workflow. [Source 1](https://github.com/ncoevoet/facet/blob/master/README.md) [Source 2](https://ncoevoet.github.io/facet/) [Source 3](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source 4](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/ncoevoet/facet/blob/master/README.md) [Source 2](https://ncoevoet.github.io/facet/) [Source 3](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source 4](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)

1. Choose the documented Docker or native route and the matching CPU or GPU profile.
2. Keep the first gallery limited to a copied photo folder and choose the applicable licensing mode before model downloads.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/ncoevoet/facet/blob/master/README.md) [Source 2](https://ncoevoet.github.io/facet/) [Source 3](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source 4](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)

1. Index a small shoot and review the ranking and burst suggestions against the original frames.
2. Adjust ratings and check the sidecar export in the receiving editor.
3. Confirm which weights and metadata fields the selected deployment uses before expanding the library.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/ncoevoet/facet/blob/master/README.md) [Source 2](https://ncoevoet.github.io/facet/) [Source 3](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source 4](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)

- **Hardware:** The author documents CPU operation and separate Apple Silicon and NVIDIA paths. The installation guide lists feature-specific VRAM profiles, including the higher tiers needed for some models.
- **Software:** The documented Docker route or Python environments and the relevant model artifacts. A browser displays the local gallery. A separate editor can read exported metadata.
- **Platforms:** The project documents Docker and native Linux and macOS routes. Check the exact host, accelerator and model path against the installation guide.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/ncoevoet/facet/blob/master/LICENSE) [Source 2](https://github.com/ncoevoet/facet/blob/master/README.md) [Source 3](https://ncoevoet.github.io/facet/) [Source 4](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source 5](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)

- **Code:** MIT
- **Weights:** MIT covers Facet’s own software. The maintainer flags noncommercial terms on some default scoring and face models and documents a commercial model selection mode. Verify exact artifacts and the use conditions independently.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The reviewable gallery can run locally. Optional remote vision services, extra compute, and the receiving editor can have separate costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/ncoevoet/facet/blob/master/README.md) [Source 2](https://ncoevoet.github.io/facet/) [Source 3](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source 4](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)

### Limitations

Aesthetic scores are approximate. Use human review on valuable shoots and select sidecar export when original files must stay untouched. [Source 1](https://github.com/ncoevoet/facet/blob/master/README.md) [Source 2](https://ncoevoet.github.io/facet/) [Source 3](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INSTALLATION.md) [Source 4](https://raw.githubusercontent.com/ncoevoet/facet/master/docs/INTEROP.md)

### Get the tool

- [Repository](https://github.com/ncoevoet/facet)
- [Documentation](https://github.com/ncoevoet/facet/blob/master/README.md)

## SubtitleMaker

Editing, captions & post-production · Video, animation & film · Word alignment, lyric timing and translated speech for picture · Accessible media & assistive creation

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prepare editable dialogue captions and a preview pass for a recorded interview, using the local CPU package.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/CodeByVibes/subtitlemaker/blob/main/LICENSE)
- **Creative results · documented:** The author demonstrates an MKV-to-SRT CLI example and shows a completed-file preview in the optional desktop app. Confirm timing and text on a rehearsal clip before batch jobs. [Source](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source](https://huggingface.co/Systran/faster-whisper-small)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source](https://huggingface.co/Systran/faster-whisper-small)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/CodeByVibes/subtitlemaker/releases/tag/v0.4.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Review the converted model’s card and terms. The separately packaged CUDA libraries have NVIDIA terms. The local CPU workflow uses local compute and initial model transfer without a metered transcription API. [Source](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source](https://huggingface.co/Systran/faster-whisper-small)

Speech overlaps, silent passages and short mixed-language cues can need manual repair. Existing caption files can be overwritten unless skip or separate-output options are selected. Source and documentation review.

### How it uses AI

Faster-whisper predicts speech and word boundaries. SubtitleMaker groups words into cues with limits for reading speed, duration and line length, then writes SRT and WebVTT. [Source](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source](https://huggingface.co/Systran/faster-whisper-small)

### Introduction

Faster-whisper predicts speech and word boundaries. SubtitleMaker groups words into cues with limits for reading speed, duration and line length, then writes SRT and WebVTT. [Source 1](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source 2](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source 3](https://huggingface.co/Systran/faster-whisper-small)

### What it is good for

Prepare editable dialogue captions and a preview pass for a recorded interview, using the local CPU package. [Source 1](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source 2](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source 3](https://huggingface.co/Systran/faster-whisper-small)

### Demo & examples

The author demonstrates an MKV-to-SRT CLI example and shows a completed-file preview in the optional desktop app. Confirm timing and text on a rehearsal clip before batch jobs. [Source 1](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source 2](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source 3](https://huggingface.co/Systran/faster-whisper-small)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source 2](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source 3](https://huggingface.co/Systran/faster-whisper-small)

1. Use the published package with Python 3.10–3.13.
2. For the CPU CLI, install the subtitlemaker package through the documented pipx or uv route. The GUI is a separate extra.
3. Allow the selected model to download and cache on first use.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source 2](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source 3](https://huggingface.co/Systran/faster-whisper-small)

1. Start with an interview excerpt and select CPU plus the small or tiny model.
2. Export SRT and WebVTT to a dedicated folder and preserve existing hand-edited files.
3. Check cue onset, proper names, reading speed and any dialogue over music in the target editor.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source 2](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source 3](https://huggingface.co/Systran/faster-whisper-small)

- **Hardware:** The author documents CPU execution, optional NVIDIA acceleration and example weight sizes of 73 MB for tiny and 462 MB for small. Minimum RAM for a real production batch is unspecified.
- **Software:** Python 3.10–3.13, faster-whisper and a selected converted model. The README states that a separate FFmpeg installation is unnecessary. The desktop extra adds PySide6.
- **Platforms:** The author tested Linux. The CPU instructions also discuss macOS and Windows as untested environments. The CUDA packaging route is Linux-specific.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/CodeByVibes/subtitlemaker/blob/main/LICENSE) [Source 2](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source 3](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source 4](https://huggingface.co/Systran/faster-whisper-small)

- **Code:** MIT
- **Weights:** Review the converted model’s card and terms. The separately packaged CUDA libraries have NVIDIA terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The local CPU workflow uses local compute and initial model transfer without a metered transcription API.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source 2](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source 3](https://huggingface.co/Systran/faster-whisper-small)

### Limitations

Speech overlaps, silent passages and short mixed-language cues can need manual repair. Existing caption files can be overwritten unless skip or separate-output options are selected. [Source 1](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md) [Source 2](https://pypi.org/pypi/subtitlemaker/0.4.0/json) [Source 3](https://huggingface.co/Systran/faster-whisper-small)

### Get the tool

- [Repository](https://github.com/CodeByVibes/subtitlemaker)
- [Documentation](https://github.com/CodeByVibes/subtitlemaker/blob/main/README.md)

## DeepFilterNet

Audio, music & voice · Editing, captions & post-production · Performance, projection & stage media

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Create a speech-cleanup comparison for a noisy 48 kHz dialogue track before mixing.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete alternative MIT and Apache-2.0 grants named by the project’s dual-license declaration and its contribution condition. The MIT grant is a valid choice for the scoped software. Models and third-party assets have separate terms. [Source](https://github.com/Rikorose/DeepFilterNet/blob/main/LICENSE)
- **Creative results · documented:** The authors publish listening examples and perceptual evaluations. Start with one excerpt and compare consonants and ambience before processing a production dialogue stem. [Source](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source](https://pypi.org/pypi/deepfilternet/json) [Source](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source](https://pypi.org/pypi/deepfilternet/json) [Source](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Rikorose/DeepFilterNet/releases/tag/v0.5.6)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The code permits MIT or Apache-2.0. Check the particular model and evaluation media separately before redistribution. The local inference workflow incurs local compute and possible model download. The hosted demo is independent of the local package. [Source](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source](https://pypi.org/pypi/deepfilternet/json) [Source](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)

Noise reduction can change room tone and acoustic detail. Speech cleaning evidence does not establish music restoration or identical delay across routes. Source and documentation review.

### How it uses AI

DeepFilterNet applies a learned spectral filter to full-band speech. The project distributes offline noise reduction and documents a LADSPA-based real-time route. [Source](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source](https://pypi.org/pypi/deepfilternet/json) [Source](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)

### Introduction

DeepFilterNet applies a learned spectral filter to full-band speech. The project distributes offline noise reduction and documents a LADSPA-based real-time route. [Source 1](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source 2](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source 3](https://pypi.org/pypi/deepfilternet/json) [Source 4](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source 5](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)

### What it is good for

Create a speech-cleanup comparison for a noisy 48 kHz dialogue track before mixing. [Source 1](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source 2](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source 3](https://pypi.org/pypi/deepfilternet/json) [Source 4](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source 5](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)

### Demo & examples

The authors publish listening examples and perceptual evaluations. Start with one excerpt and compare consonants and ambience before processing a production dialogue stem. [Source 1](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source 2](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source 3](https://pypi.org/pypi/deepfilternet/json) [Source 4](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source 5](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source 2](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source 3](https://pypi.org/pypi/deepfilternet/json) [Source 4](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source 5](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)

1. Choose the upstream prebuilt deep-filter release for the supported machine or the Python package route.
2. For the Python route, prepare a compatible PyTorch and torchaudio environment, then use the publisher package.
3. Check which model the selected release uses.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source 2](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source 3](https://pypi.org/pypi/deepfilternet/json) [Source 4](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source 5](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)

1. Export a short 48 kHz WAV of the noisy dialogue and preserve the original.
2. Apply the offline route into a new output folder and compare with the input at matched listening level.
3. If used on a timeline, check latency and whether delay compensation suits the cut.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source 2](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source 3](https://pypi.org/pypi/deepfilternet/json) [Source 4](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source 5](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)

- **Hardware:** The Rust filter demonstrates a CPU-oriented path. GPU acceleration is documented for the PyTorch route. Minimum RAM and storage for an actual batch are unspecified.
- **Software:** A platform-matched upstream binary or Python with PyTorch, torchaudio and the package. The offline binary documents 48 kHz WAV input. The LADSPA workflow uses a separately configured host.
- **Platforms:** Project material names Linux, macOS and Windows for the framework. View actual binaries and Python wheel targets for the selected route. Linux is the documented UI demo and training environment.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Rikorose/DeepFilterNet/blob/main/LICENSE) [Source 2](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source 3](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source 4](https://pypi.org/pypi/deepfilternet/json) [Source 5](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source 6](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)

- **Code:** MIT
- **Weights:** The code permits MIT or Apache-2.0. Check the particular model and evaluation media separately before redistribution.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The local inference workflow incurs local compute and possible model download. The hosted demo is independent of the local package.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source 2](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source 3](https://pypi.org/pypi/deepfilternet/json) [Source 4](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source 5](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)

### Limitations

Noise reduction can change room tone and acoustic detail. Speech cleaning evidence does not establish music restoration or identical delay across routes. [Source 1](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md) [Source 2](https://rikorose.github.io/DeepFilterNet2-Samples/) [Source 3](https://pypi.org/pypi/deepfilternet/json) [Source 4](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-MIT) [Source 5](https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/LICENSE-APACHE)

### Get the tool

- [Repository](https://github.com/Rikorose/DeepFilterNet)
- [Documentation](https://github.com/Rikorose/DeepFilterNet/blob/main/README.md)

## Causal Forcing

Video, animation & film · VFX, compositing & relighting

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Experiment with generating short video takes from prompts for a moving-image look study.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/thu-ml/Causal-Forcing/blob/main/LICENSE)
- **Creative results · documented:** The paper and project examples show short generated sequences. The docs distinguish the native 81-frame setup from extensions intended for longer generation. [Source](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Review the Wan base model, released distillation checkpoint and training-data terms for the selected configuration. Local inference requires suitable compute and downloading checkpoint files. Training and long-video extensions carry separate requirements. [Source](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)

Native examples target brief sequences. Coherence of longer or unusually staged media remains an extension-specific question. Source and documentation review.

### How it uses AI

The authors distill an autoregressive diffusion pipeline so a video model generates successive frames or chunks with fewer denoising steps. The repository includes inference configurations and separate checkpoints. [Source](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)

### Introduction

The authors distill an autoregressive diffusion pipeline so a video model generates successive frames or chunks with fewer denoising steps. The repository includes inference configurations and separate checkpoints. [Source 1](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)

### What it is good for

Experiment with generating short video takes from prompts for a moving-image look study. [Source 1](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)

### Demo & examples

The paper and project examples show short generated sequences. The docs distinguish the native 81-frame setup from extensions intended for longer generation. [Source 1](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)

1. Use the documented Python 3.10 environment and the compatible FlashAttention build.
2. Fetch the upstream Wan base checkpoint and the matching Causal Forcing weighting file and config.
3. Start from an inference configuration with its released checkpoint before exploring training.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)

1. Prepare several short prompts with clear subject motion and run the selected inference route.
2. Compare adjacent frames for identity and motion drift.
3. Export useful takes for a separate edit and record the chosen configuration and checkpoint.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)

- **Hardware:** The documented inference environment uses CUDA-oriented libraries. A universal memory minimum across Wan variants is unspecified.
- **Software:** Python 3.10, project requirements, CLIP and FlashAttention. Wan and Causal Forcing checkpoints are distinct dependencies.
- **Platforms:** The source documents a conda and CUDA-oriented route. Confirm platform-specific builds before assuming Windows, macOS or CPU support.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/thu-ml/Causal-Forcing/blob/main/LICENSE) [Source 2](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** Review the Wan base model, released distillation checkpoint and training-data terms for the selected configuration.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local inference requires suitable compute and downloading checkpoint files. Training and long-video extensions carry separate requirements.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)

### Limitations

Native examples target brief sequences. Coherence of longer or unusually staged media remains an extension-specific question. [Source 1](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/thu-ml/Causal-Forcing)
- [Documentation](https://github.com/thu-ml/Causal-Forcing/blob/main/README.md)

## H3 Editor

Video, animation & film · Editing, captions & post-production · Node-based motion graphics and procedural handoffs

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Develop several image-conditioned shots with generated motion and cut the takes together on a timeline within ComfyUI.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU grant and compared its operative terms, warranty, liability and standard application appendix to the retained reference. Separate weights, media, plug-ins and services may have their own terms. [Source](https://github.com/igorls/comfyui-h3-editor/blob/main/LICENSE)
- **Creative results · documented:** The author’s README shows a four-shot cut, timeline and cast controls. Scope this review to conventional shot generation and edit operations. [Source](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/igorls/comfyui-h3-editor/releases/tag/v0.18.1)
- **Independent use · verified:** An independent user reported generating and reviewing existing takes, then identified a gap in retrieving the exact generation settings for a saved take. [Source](https://github.com/igorls/comfyui-h3-editor/issues/18)
- **Models, services and costs · documented:** H3 checkpoints, adapters and optional image providers each have their own terms. Some optional files use an authenticated model host. The documented local path uses GPU compute and model storage. Hosted runs or selected providers may introduce separate costs. [Source](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)

Keep a small project while testing transitions and model compatibility. Sprite draft, midpoint guidance and the optional upscaler have explicitly experimental routes. Source and documentation review. Record the settings with each take. Current user feedback identifies a missing way to recover the exact original generation settings.

### How it uses AI

The editor assembles ComfyUI graphs for MiniMax H3 generation, maintains shot/take state, and places rendered clips and sound in an editable sequence. [Source](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)

### Introduction

The editor assembles ComfyUI graphs for MiniMax H3 generation, maintains shot/take state, and places rendered clips and sound in an editable sequence. [Source 1](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)

### What it is good for

Develop several image-conditioned shots with generated motion and cut the takes together on a timeline within ComfyUI. [Source 1](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)

### Demo & examples

The author’s README shows a four-shot cut, timeline and cast controls. Scope this review to conventional shot generation and edit operations. [Source 1](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)

1. Install H3 Editor using the registry or the documented custom_nodes folder route.
2. Install its requirements in ComfyUI’s Python environment, using the specific portable interpreter on the documented Windows route.
3. Choose the matching H3 model files in the editor’s model setup and confirm any optional components.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)

1. Create two shots with neighboring camera framing and a shared reference.
2. Generate separate takes, then trim and sequence the selected clips with retained audio.
3. Export a short proof and review model consistency and timeline timing.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)

- **Hardware:** The model documentation cited by the project gives 24 GB-class RTX guidance for the selected INT8 files. A universal VRAM minimum across routes is unspecified.
- **Software:** ComfyUI, the editor pack, its FFmpeg/format dependencies and appropriate H3 model files. Separate optional model or upscaler packages have their own requirements.
- **Platforms:** The README documents a Windows portable path and general ComfyUI custom-node setup. Other hardware/OS combinations require confirmation for the selected checkpoint.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/igorls/comfyui-h3-editor/blob/main/LICENSE) [Source 2](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)

- **Code:** GPL-3.0
- **Weights:** H3 checkpoints, adapters and optional image providers each have their own terms. Some optional files use an authenticated model host.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The documented local path uses GPU compute and model storage. Hosted runs or selected providers may introduce separate costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)

### Limitations

Keep a small project while testing transitions and model compatibility. Sprite draft, midpoint guidance and the optional upscaler have explicitly experimental routes. Record the settings with each take. Current user feedback identifies a missing way to recover the exact original generation settings. [Source 1](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md) [Source 2](https://github.com/igorls/comfyui-h3-editor/issues/18)

### Get the tool

- [Repository](https://github.com/igorls/comfyui-h3-editor)
- [Documentation](https://github.com/igorls/comfyui-h3-editor/blob/main/README.md)

## ComfyUI P-H3 Image Tool

Images & design · Typography, fonts & layout · Node-based motion graphics and procedural handoffs

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Develop a layered illustration with an editable background extension and project text.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/LICENSE)
- **Creative results · documented:** The Japanese and English README describes previewing outpainting and committing it to a layer. It records historic browser/GPU evidence and current regression-test boundaries. [Source](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/releases/tag/v0.9.4)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Checkpoint, optional prompt encoder and adapter terms differ from the MIT node package. The local route uses the installed model and compute. Verify terms and charges for any alternate hosted model route. [Source](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)

The current maintainer reports test coverage limitations for new UI actions, live startup and GPU inference. Validate a small composition before depending on it. Source and documentation review.

### How it uses AI

The custom node package orchestrates P-H3 and MiniMax H3 image inference in a layered editor. Its workflows include generated canvas expansion and learned subject-background separation. [Source](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)

### Introduction

The custom node package orchestrates P-H3 and MiniMax H3 image inference in a layered editor. Its workflows include generated canvas expansion and learned subject-background separation. [Source 1](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)

### What it is good for

Develop a layered illustration with an editable background extension and project text. [Source 1](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)

### Demo & examples

The Japanese and English README describes previewing outpainting and committing it to a layer. It records historic browser/GPU evidence and current regression-test boundaries. [Source 1](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)

1. Install the node bundle in the appropriate ComfyUI custom node directory.
2. Choose a documented model and confirm the provider’s ComfyUI version and files.
3. Preserve the user project directory before upgrading.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)

1. Load a reference layer and extend one side of the canvas.
2. Generate a preview, compare the edge with the original and accept it as a layer when satisfactory.
3. Use the text or foreground workflow separately and inspect exported typography and masks.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)

- **Hardware:** Consult the chosen checkpoint requirements. Current sources do not provide a universal minimum VRAM or storage for the editor workflow.
- **Software:** ComfyUI with the project’s extension, matching inference components and selected model files. Optional prompt helpers and LoRAs are separate.
- **Platforms:** Documentation is available in Japanese and English. OS and GPU support depend on the ComfyUI and checkpoint combination.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/LICENSE) [Source 2](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)

- **Code:** MIT
- **Weights:** Checkpoint, optional prompt encoder and adapter terms differ from the MIT node package.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The local route uses the installed model and compute. Verify terms and charges for any alternate hosted model route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)

### Limitations

The current maintainer reports test coverage limitations for new UI actions, live startup and GPU inference. Validate a small composition before depending on it. [Source 1](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool)
- [Documentation](https://github.com/ukr8b3g-cmyk/ComfyUI-PH3-Image-Tool/blob/main/README.md)

## Pixels2GenAI

Computational art & creative coding · Creative learning & authoring · Browser tools & web media

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Teach a model-driven visual sketch after covering pixel manipulation and geometric drawing.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/burakkagann/Pixels2GenAI/blob/main/LICENSE)
- **Creative results · documented:** The curriculum index covers the project outputs and separate documentation build. Pick an advanced generative-module example alongside an introductory pixel exercise. [Source](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/burakkagann/Pixels2GenAI/releases/tag/v1.0.0-dreambooth-lora)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Course code is MIT. Review separately acquired models and proprietary host terms for the chosen exercise. Local modules use local compute. Some advanced paths may require a separately licensed host or model download. [Source](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)

Curriculum documentation does not establish a reproducible result for every module or platform. Review the exact advanced exercise and dependencies. Source and documentation review.

### How it uses AI

The open curriculum includes progressively implemented creative coding and neural-generation exercises, with model dependencies for its advanced AI modules and a TouchDesigner integration module. [Source](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)

### Introduction

The open curriculum includes progressively implemented creative coding and neural-generation exercises, with model dependencies for its advanced AI modules and a TouchDesigner integration module. [Source 1](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)

### What it is good for

Teach a model-driven visual sketch after covering pixel manipulation and geometric drawing. [Source 1](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)

### Demo & examples

The curriculum index covers the project outputs and separate documentation build. Pick an advanced generative-module example alongside an introductory pixel exercise. [Source 1](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)

1. Use the published Python version range and an isolated environment.
2. Install the project with the documented ML extra for the neural modules.
3. Build or read the project documentation and scope any separate host requirements.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)

1. Try a small visual pattern in the early modules to understand the input representation.
2. Follow the relevant neural module with a known input and vary one parameter.
3. Compare the visual structures and record the effect of the chosen model and input.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)

- **Hardware:** The README recommends a GPU for neural modules. The project documents no universal RAM or VRAM minimum.
- **Software:** The README recommends Python 3.11 and documents 3.9–3.12, with platform-specific environment commands. ML extras and external creative hosts depend on the module.
- **Platforms:** The setup instructions cover Windows, macOS and Linux. Check the separate TouchDesigner support for that module.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/burakkagann/Pixels2GenAI/blob/main/LICENSE) [Source 2](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)

- **Code:** MIT
- **Weights:** Course code is MIT. Review separately acquired models and proprietary host terms for the chosen exercise.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local modules use local compute. Some advanced paths may require a separately licensed host or model download.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)

### Limitations

Curriculum documentation does not establish a reproducible result for every module or platform. Review the exact advanced exercise and dependencies. [Source 1](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/burakkagann/Pixels2GenAI)
- [Documentation](https://github.com/burakkagann/Pixels2GenAI/blob/main/README.md)

## Emotica

Avatars, digital humans & lip sync · Games & production pipelines · Images & design

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Build a set of expression variants from one reference portrait for an illustrated avatar or a game prototype.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/deepratna-awale/Emotica/blob/main/LICENSE)
- **Creative results · documented:** The authors supply expression examples and show a separate Wan 2.2 animation route. Review the still-expression route first. [Source](https://github.com/deepratna-awale/Emotica/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/deepratna-awale/Emotica/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/deepratna-awale/Emotica/releases/tag/v2.3.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Checkpoint, expression adapter, avatar asset and optional motion model terms are separate from the MIT code. Local inference uses compute and weight downloads. Check hosting charges and external asset access separately. [Source](https://github.com/deepratna-awale/Emotica/blob/main/README.md)

Identity details and clothing edges may change. Animation and rigged model export are separate workflows. Source and documentation review.

### How it uses AI

The software uses diffusion and expression LoRAs to repaint facial expression while preserving the surrounding reference image as much as possible. It integrates with several local image-generation hosts. [Source](https://github.com/deepratna-awale/Emotica/blob/main/README.md)

### Introduction

The software uses diffusion and expression LoRAs to repaint facial expression while preserving the surrounding reference image as much as possible. It integrates with several local image-generation hosts. [Source 1](https://github.com/deepratna-awale/Emotica/blob/main/README.md)

### What it is good for

Build a set of expression variants from one reference portrait for an illustrated avatar or a game prototype. [Source 1](https://github.com/deepratna-awale/Emotica/blob/main/README.md)

### Demo & examples

The authors supply expression examples and show a separate Wan 2.2 animation route. Review the still-expression route first. [Source 1](https://github.com/deepratna-awale/Emotica/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/deepratna-awale/Emotica/blob/main/README.md)

1. Choose one documented host such as ComfyUI or an available Stable Diffusion interface.
2. Install the matching extension using the official host-specific guide.
3. Select a supported base model and the applicable expression adapters.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/deepratna-awale/Emotica/blob/main/README.md)

1. Import a reference for which you have the necessary rights.
2. Generate a small subset of contrasting expressions and inspect face, pose and costume edges.
3. Keep the same crop and lighting as you export variants for the target engine.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/deepratna-awale/Emotica/blob/main/README.md)

- **Hardware:** Model and host requirements determine GPU, memory and disk needs. The current scope does not establish a universal hardware minimum.
- **Software:** A supported diffusion host and checkpoint or the project’s separately described standalone route. Some adapter downloads require a Civitai account/key.
- **Platforms:** The source documents several host integrations. Confirm the particular host, build and operating system before installation.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/deepratna-awale/Emotica/blob/main/LICENSE) [Source 2](https://github.com/deepratna-awale/Emotica/blob/main/README.md)

- **Code:** MIT
- **Weights:** Checkpoint, expression adapter, avatar asset and optional motion model terms are separate from the MIT code.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local inference uses compute and weight downloads. Check hosting charges and external asset access separately.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/deepratna-awale/Emotica/blob/main/README.md)

### Limitations

Identity details and clothing edges may change. Animation and rigged model export are separate workflows. [Source 1](https://github.com/deepratna-awale/Emotica/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/deepratna-awale/Emotica)
- [Documentation](https://github.com/deepratna-awale/Emotica/blob/main/README.md)

## Sidekick

Mobile, edge & on-device creation · Accessible media & assistive creation · Audio, music & voice

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Collect voice annotations and reference-photo context for a location scout using the documented Android development route.

Evidence checked: 2026-11-30. No local execution implied.

Why Experimental: The current project status places the Android release in preparation with no support guarantee and the iOS route planned. https://github.com/robert-whiteley/sidekick/blob/main/README.md

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/robert-whiteley/sidekick/blob/main/LICENSE)
- **Creative results · documented:** The source describes capture through the Android workflow and documents a Pixel 5 CPU test by the author. Current Play distribution is in preparation. [Source](https://github.com/robert-whiteley/sidekick/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/robert-whiteley/sidekick/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Third-party model and runtime terms appear in the project notices and apply independently of Apache-2.0 code. Documented inference uses phone compute. Initial model downloads and any independent specialist support are separate. [Source](https://github.com/robert-whiteley/sidekick/blob/main/README.md)

App release preparation leaves distribution and production accessibility unverified. Assess saved context and device behavior before relying on it. Source and documentation review.

### How it uses AI

On-device models describe camera input and handle speech, with project features for saving an image and voice context into local memory. [Source](https://github.com/robert-whiteley/sidekick/blob/main/README.md)

### Introduction

On-device models describe camera input and handle speech, with project features for saving an image and voice context into local memory. [Source 1](https://github.com/robert-whiteley/sidekick/blob/main/README.md)

### What it is good for

Collect voice annotations and reference-photo context for a location scout using the documented Android development route. [Source 1](https://github.com/robert-whiteley/sidekick/blob/main/README.md)

### Demo & examples

The source describes capture through the Android workflow and documents a Pixel 5 CPU test by the author. Current Play distribution is in preparation. [Source 1](https://github.com/robert-whiteley/sidekick/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/robert-whiteley/sidekick/blob/main/README.md)

1. Review the documented Android development and Expo requirements.
2. Use the project’s Android build route and initial model setup for the tested workflow.
3. Check microphone, camera and on-device storage controls before a field session.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/robert-whiteley/sidekick/blob/main/README.md)

1. Photograph a location reference with permission and record a brief voice note.
2. Ask a narrow question based on the photo and compare the generated answer to the actual scene.
3. Inspect the saved entry and test its deletion or retrieval behavior on non-sensitive examples.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/robert-whiteley/sidekick/blob/main/README.md)

- **Hardware:** The developer reports Android testing on a Pixel 5 with 8 GB RAM using CPU. This identifies the test device. Minimum RAM and on-device throughput remain unverified.
- **Software:** Expo Android project, supported on-device model artifacts and the documented download route. Third-party notices accompany the app.
- **Platforms:** Android-first. iOS support is planned in the source documentation.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/robert-whiteley/sidekick/blob/main/LICENSE) [Source 2](https://github.com/robert-whiteley/sidekick/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** Third-party model and runtime terms appear in the project notices and apply independently of Apache-2.0 code.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Documented inference uses phone compute. Initial model downloads and any independent specialist support are separate.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/robert-whiteley/sidekick/blob/main/README.md)

### Limitations

App release preparation leaves distribution and production accessibility unverified. Assess saved context and device behavior before relying on it. [Source 1](https://github.com/robert-whiteley/sidekick/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/robert-whiteley/sidekick)
- [Documentation](https://github.com/robert-whiteley/sidekick/blob/main/README.md)

## MiniMax H3 Image MLX

Images & design · Photography, restoration & color

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Test a single-reference generative edit on Apple Silicon using the project’s documented SSD-streamed weights.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/LICENSE)
- **Creative results · documented:** The author describes a reference-image edit command and publishes a validation directory and device measurements. Treat those as maintainer measurements for the tested configuration. [Source](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The weights use the separate MiniMax H3 Image Community License and are gated. Review its conditions for the intended output and use. Local processing uses Mac compute and substantial disk space for weights. [Source](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)

This scope covers the currently described bfloat16 route. Model access, speed and outcomes for other configurations remain separate. Source and documentation review.

### How it uses AI

This MLX port supplies a local image-generation and reference-editing implementation for MiniMax H3 Image, with bfloat16 weights streamed from disk. [Source](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)

### Introduction

This MLX port supplies a local image-generation and reference-editing implementation for MiniMax H3 Image, with bfloat16 weights streamed from disk. [Source 1](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)

### What it is good for

Test a single-reference generative edit on Apple Silicon using the project’s documented SSD-streamed weights. [Source 1](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)

### Demo & examples

The author describes a reference-image edit command and publishes a validation directory and device measurements. Treat those as maintainer measurements for the tested configuration. [Source 1](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)

1. Use an Apple Silicon environment and the project’s documented Python installation.
2. Review and accept the separate model conditions on the official model host where appropriate.
3. Plan for the documented disk download and allow the first use to cache the weights.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)

1. Choose a small photo or illustration with a distinct subject.
2. Apply a narrow reference edit and compare shadows, text and identity details to the original.
3. Log model version, prompt and output for reproducibility before a batch.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)

- **Hardware:** The README lists a 94 GB model download and author-measured memory for its route. Real usage depends on resolution and configuration.
- **Software:** An MLX-supported Python environment and access to the gated MiniMax H3 Image checkpoint. The port’s code and model are distributed separately.
- **Platforms:** Apple Silicon MLX is the documented target. Treat other platforms as outside this source review.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/LICENSE) [Source 2](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** The weights use the separate MiniMax H3 Image Community License and are gated. Review its conditions for the intended output and use.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local processing uses Mac compute and substantial disk space for weights.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)

### Limitations

This scope covers the currently described bfloat16 route. Model access, speed and outcomes for other configurations remain separate. [Source 1](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/felix-ab/minimax-h3-image-mlx)
- [Documentation](https://github.com/felix-ab/minimax-h3-image-mlx/blob/main/README.md)

## ElevenVoice

Audio, music & voice · Video, animation & film · Word alignment, lyric timing and translated speech for picture

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a dialogue draft or dubbed excerpt with a locally configured voice workflow.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU grant and compared its operative terms, warranty, liability and standard application appendix to the retained reference. Separate weights, media, plug-ins and services may have their own terms. [Source](https://github.com/Hylanderry/ElevenVoice/blob/main/LICENSE)
- **Creative results · documented:** The maintainers document local workflow routes and include app packages and examples. Use a brief script with permissioned reference audio for a scoped comparison. [Source](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Hylanderry/ElevenVoice/releases/tag/v2.0.1)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** AGPL software obligations apply to the distributed app. Voice models, recordings and external dependencies have separate rights. Local generation uses local machine resources and downloads. Confirm any optional cloud route separately. [Source](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)

Voice likeness, intelligibility and timing need human review. Select reference audio with permission and verify platform support. Source and documentation review.

### How it uses AI

The project combines local text-to-speech and voice cloning with speech transcription and dubbing-oriented controls through a web and desktop codebase. [Source](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)

### Introduction

The project combines local text-to-speech and voice cloning with speech transcription and dubbing-oriented controls through a web and desktop codebase. [Source 1](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)

### What it is good for

Prototype a dialogue draft or dubbed excerpt with a locally configured voice workflow. [Source 1](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)

### Demo & examples

The maintainers document local workflow routes and include app packages and examples. Use a brief script with permissioned reference audio for a scoped comparison. [Source 1](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)

1. Choose the documented local install for the operating system and device.
2. Set up the selected inference backend and named model artifacts.
3. Check the voice and output storage options before making any recording.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)

1. Create a brief voice sample you have rights to use and enter a short script.
2. Generate several lines and compare pacing to the target scene.
3. Review timing and pronunciation manually before export or dubbing.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)

- **Hardware:** CPU/GPU suitability depends on the selected model and package. Confirm the model-specific memory and storage documentation.
- **Software:** The repository includes the application, local backends and platform-specific components. Review the selected model and setup route.
- **Platforms:** The project lists multiple desktop and mobile routes. Check the named packages and platform-specific setup for your actual target.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Hylanderry/ElevenVoice/blob/main/LICENSE) [Source 2](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)

- **Code:** AGPL-3.0
- **Weights:** AGPL software obligations apply to the distributed app. Voice models, recordings and external dependencies have separate rights.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local generation uses local machine resources and downloads. Confirm any optional cloud route separately.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)

### Limitations

Voice likeness, intelligibility and timing need human review. Select reference audio with permission and verify platform support. [Source 1](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Hylanderry/ElevenVoice)
- [Documentation](https://github.com/Hylanderry/ElevenVoice/blob/main/README.md)

## Wonder Captions

Accessible media & assistive creation · Editing, captions & post-production · Accessible live captions and signed media

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Make and revise a Hindi or Hinglish caption draft in the documented local-browser workflow.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/wondermayank/wondercaptions/blob/main/LICENSE-APACHE)
- **Creative results · documented:** The source describes a hosted editor and example styles. It documents download-on-first-use for models and a smaller model route for browsers without WebGPU. [Source](https://github.com/wondermayank/wondercaptions/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/wondermayank/wondercaptions/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The repository includes Apache and MIT notices. Transcription and conversion model terms need independent review. Local inference uses local compute and first-use model transfer. No paid API is specified for the scoped route. [Source](https://github.com/wondermayank/wondercaptions/blob/main/README.md)

Speaker overlaps and code-switching warrant manual correction. Browser availability and large-file exports depend on the device. Source and documentation review.

### How it uses AI

The web app runs a Whisper transcription model through Transformers.js and provides a separate Hindi-to-Hinglish conversion model. Its editor exports subtitle tracks and rendered video. [Source](https://github.com/wondermayank/wondercaptions/blob/main/README.md)

### Introduction

The web app runs a Whisper transcription model through Transformers.js and provides a separate Hindi-to-Hinglish conversion model. Its editor exports subtitle tracks and rendered video. [Source 1](https://github.com/wondermayank/wondercaptions/blob/main/README.md)

### What it is good for

Make and revise a Hindi or Hinglish caption draft in the documented local-browser workflow. [Source 1](https://github.com/wondermayank/wondercaptions/blob/main/README.md)

### Demo & examples

The source describes a hosted editor and example styles. It documents download-on-first-use for models and a smaller model route for browsers without WebGPU. [Source 1](https://github.com/wondermayank/wondercaptions/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/wondermayank/wondercaptions/blob/main/README.md)

1. Use the published app or its documented static distribution.
2. Use a supported browser and let the app obtain its model artifacts.
3. Check which transcription model and backend the interface selects.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/wondermayank/wondercaptions/blob/main/README.md)

1. Import a short clip with mixed dialogue and run transcription.
2. Review the selected script, punctuation, reading speed and cue timing.
3. Export SRT or VTT for editable delivery, or the rendered video when a burned-in caption is required.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/wondermayank/wondercaptions/blob/main/README.md)

- **Hardware:** WebGPU support enables the documented default model. Per-device RAM and speed for a full production input are unspecified.
- **Software:** Modern browser with the selected backend and access to model assets. The app describes a service worker and installable browser workflow.
- **Platforms:** Browser-based. Stable device support depends on the runtime and export features, so verify on the target browser and OS.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/wondermayank/wondercaptions/blob/main/LICENSE-APACHE) [Source 2](https://github.com/wondermayank/wondercaptions/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** The repository includes Apache and MIT notices. Transcription and conversion model terms need independent review.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local inference uses local compute and first-use model transfer. No paid API is specified for the scoped route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/wondermayank/wondercaptions/blob/main/README.md)

### Limitations

Speaker overlaps and code-switching warrant manual correction. Browser availability and large-file exports depend on the device. [Source 1](https://github.com/wondermayank/wondercaptions/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/wondermayank/wondercaptions)
- [Documentation](https://github.com/wondermayank/wondercaptions/blob/main/README.md)

## Makokolor

Photography, restoration & color · Neural film scan, color and reflection recovery · Mobile, edge & on-device creation

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Try a reversible on-device restoration pass on a digitized family or archive photograph.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU grant and compared its operative terms, warranty, liability and standard application appendix to the retained reference. Separate weights, media, plug-ins and services may have their own terms. [Source](https://github.com/rekluzlabs/Makokolor/blob/main/LICENSE)
- **Creative results · documented:** The current README shows before/after examples and identifies its model stack. The documentation warns of relocated model links. [Source](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/rekluzlabs/Makokolor/releases/tag/v104)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Check code and model licenses separately, especially the face and colorization assets supplied via model hubs. Local processing uses phone resources. Initial model transfer is required, and the current download locations need confirmation. [Source](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)

Restored detail and color are inferred. The project acknowledges outdated source links, so verify the selected weights before committing to a workflow. Source and documentation review.

### How it uses AI

The Android app runs ONNX restoration stages for noise and artifacts, upscaling, optional face processing and colorization. [Source](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)

### Introduction

The Android app runs ONNX restoration stages for noise and artifacts, upscaling, optional face processing and colorization. [Source 1](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)

### What it is good for

Try a reversible on-device restoration pass on a digitized family or archive photograph. [Source 1](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)

### Demo & examples

The current README shows before/after examples and identifies its model stack. The documentation warns of relocated model links. [Source 1](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)

1. Use the documented Android project or package with a supported Android version.
2. Allow first-use model downloads only after confirming the current model sources.
3. Retain the original scan separately from the restoration workflow.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)

1. Choose a small reference image and preview one enhancement stage at a time.
2. Compare skin, texture and contrast against the original.
3. Save a separate copy and annotate any illustrative colorization.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)

- **Hardware:** The author recommends Android 14 and approximately 800 MB free for model storage. Device-level minimum compute is unspecified.
- **Software:** Android and ONNX Runtime, with the named SCUnet, Real-ESRGAN and optional face/colorization checkpoints.
- **Platforms:** Android is documented. Older Android releases have unconfirmed compatibility.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/rekluzlabs/Makokolor/blob/main/LICENSE) [Source 2](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)

- **Code:** GPL-3.0
- **Weights:** Check code and model licenses separately, especially the face and colorization assets supplied via model hubs.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local processing uses phone resources. Initial model transfer is required, and the current download locations need confirmation.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)

### Limitations

Restored detail and color are inferred. The project acknowledges outdated source links, so verify the selected weights before committing to a workflow. [Source 1](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/rekluzlabs/Makokolor)
- [Documentation](https://github.com/rekluzlabs/Makokolor/blob/main/README.md)

## FreeCAD MCP Server

3D printing & generative CAD · 3D, reconstruction & assets

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Create and inspect an editable test part in FreeCAD with a model-powered agent driving CAD commands.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/LICENSE)
- **Creative results · documented:** The authors show source-controlled examples including a flanged shaft with modeled features, plus a dated host and FreeCAD version test. [Source](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/JakobThiessen/FreeCad_MCP_Server/releases/tag/v1.1.2)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Model provider terms and FreeCAD distribution terms are separate from the bridge’s MIT license. FreeCAD and the bridge use local compute. A selected hosted AI assistant or API may have separate costs. [Source](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)

AI commands can generate geometrically valid parts with incorrect dimensions or intended constraints. FEM and some workbenches are outside the current bridge scope. Source and documentation review.

### How it uses AI

An MCP bridge connects the selected AI assistant to a running FreeCAD instance, enabling it to construct and revise parameters, sketches and modeling operations. [Source](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)

### Introduction

An MCP bridge connects the selected AI assistant to a running FreeCAD instance, enabling it to construct and revise parameters, sketches and modeling operations. [Source 1](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)

### What it is good for

Create and inspect an editable test part in FreeCAD with a model-powered agent driving CAD commands. [Source 1](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)

### Demo & examples

The authors show source-controlled examples including a flanged shaft with modeled features, plus a dated host and FreeCAD version test. [Source 1](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)

1. Install the documented FreeCAD app and matching bridge and MCP runtime versions.
2. Use the project’s addon installer and verify the FreeCAD-side connection.
3. Configure an MCP-capable assistant and a backend appropriate for the work.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)

1. Ask for a small parameterized plate with dimensions and a visible constraint tree.
2. Inspect each operation in FreeCAD and verify the resulting geometry and units.
3. Modify a parameter and export the desired interchange format after validation.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)

- **Hardware:** The author tests named desktop setups. A universal hardware minimum is unspecified and the chosen model may have its own requirements.
- **Software:** FreeCAD 1.1.4 is the stated reference, with matching add-on and MCP bridge, plus the selected assistant/model.
- **Platforms:** Windows is the reference platform and Ubuntu 24.04 under WSL2 has a documented test. Check the status of native Linux and Mac paths against the current release.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/LICENSE) [Source 2](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)

- **Code:** MIT
- **Weights:** Model provider terms and FreeCAD distribution terms are separate from the bridge’s MIT license.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** FreeCAD and the bridge use local compute. A selected hosted AI assistant or API may have separate costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)

### Limitations

AI commands can generate geometrically valid parts with incorrect dimensions or intended constraints. FEM and some workbenches are outside the current bridge scope. [Source 1](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/JakobThiessen/FreeCad_MCP_Server)
- [Documentation](https://github.com/JakobThiessen/FreeCad_MCP_Server/blob/main/README.md)

## Oscar for FreeCAD

3D printing & generative CAD · 3D, reconstruction & assets

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Draft an adjustable fixture or simple stage fabrication part in FreeCAD from written dimensions.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/Originshape/Oscar-Freecad/blob/main/LICENSE)
- **Creative results · documented:** The author documents modeling a flanged part and provides a step-by-step add-on and model connection guide. [Source](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Originshape/Oscar-Freecad/releases/tag/0.2.1)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The add-on code is Apache-2.0. Confirm model, hosted provider and input-design terms separately. Service, API or local compute costs depend on the selected backend. [Source](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)

Review generated units, constraints and fabrication tolerances. A render or valid part file alone does not establish print or machining readiness. Source and documentation review.

### How it uses AI

Oscar uses a selectable model to plan and compose FreeCAD operations, such as a parameter spreadsheet, constrained sketches and part features. [Source](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)

### Introduction

Oscar uses a selectable model to plan and compose FreeCAD operations, such as a parameter spreadsheet, constrained sketches and part features. [Source 1](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)

### What it is good for

Draft an adjustable fixture or simple stage fabrication part in FreeCAD from written dimensions. [Source 1](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)

### Demo & examples

The author documents modeling a flanged part and provides a step-by-step add-on and model connection guide. [Source 1](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)

1. Locate Oscar in the documented FreeCAD Addon Manager.
2. Install the add-on and select an available model route, including the separately documented local option.
3. Review the model selection and permissions for any hosted path.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)

1. Describe a small plate, profile or fixture with explicit units.
2. Inspect the feature tree and check generated dimensions and constraints.
3. Adjust one parameter and verify the resulting geometry before exporting.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)

- **Hardware:** FreeCAD and the selected model determine system needs. No universal RAM or VRAM minimum was established for the scoped workflow.
- **Software:** FreeCAD and the Oscar add-on, with an OriginShape account or the documented alternate model/backend.
- **Platforms:** Use a supported FreeCAD platform and verify addon and model compatibility on that machine.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Originshape/Oscar-Freecad/blob/main/LICENSE) [Source 2](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** The add-on code is Apache-2.0. Confirm model, hosted provider and input-design terms separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Service, API or local compute costs depend on the selected backend.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)

### Limitations

Review generated units, constraints and fabrication tolerances. A render or valid part file alone does not establish print or machining readiness. [Source 1](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Originshape/Oscar-Freecad)
- [Documentation](https://github.com/Originshape/Oscar-Freecad/blob/main/README.md)

## Local3D

3D, reconstruction & assets · Games & production pipelines · Semantic scene graphs and reusable 3D objects

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Turn a reference prop image into a draft textured mesh on an Apple Silicon workstation.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/crafter-station/local3d/blob/main/LICENSE)
- **Creative results · documented:** The source provides a quick start with model choices and documents model-specific quality, storage and conversion options. [Source](https://github.com/crafter-station/local3d/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/crafter-station/local3d/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Review the selected mesh provider and optional image-model license individually. They have distinct terms. Local inference and exports use device compute and checkpoint storage. External providers or models can have separate charges. [Source](https://github.com/crafter-station/local3d/blob/main/README.md)

Single-view input can hide geometry or confuse materials. Inspect the unseen side and verify topology before handing a generated prop to production. Source and documentation review.

### How it uses AI

Local3D connects image-conditioned generators to headless Blender processing and exports the result as GLB or BLEND. A separate FLUX workflow can create a starting image. [Source](https://github.com/crafter-station/local3d/blob/main/README.md)

### Introduction

Local3D connects image-conditioned generators to headless Blender processing and exports the result as GLB or BLEND. A separate FLUX workflow can create a starting image. [Source 1](https://github.com/crafter-station/local3d/blob/main/README.md)

### What it is good for

Turn a reference prop image into a draft textured mesh on an Apple Silicon workstation. [Source 1](https://github.com/crafter-station/local3d/blob/main/README.md)

### Demo & examples

The source provides a quick start with model choices and documents model-specific quality, storage and conversion options. [Source 1](https://github.com/crafter-station/local3d/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/crafter-station/local3d/blob/main/README.md)

1. Prepare the documented Apple Silicon environment and a supported Blender installation.
2. Install one named mesh provider and obtain its weights according to the project guide.
3. Begin with Stable Fast 3D or the specifically selected one-image route.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/crafter-station/local3d/blob/main/README.md)

1. Use a clear picture of one object with room around the silhouette.
2. Generate a mesh and inspect its scale, material and triangle structure.
3. Open the GLB or BLEND in the receiving tool and compare with the reference from several angles.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/crafter-station/local3d/blob/main/README.md)

- **Hardware:** The documented SF3D example uses an approximately 4.02 GB checkpoint with additional memory. Other providers require materially different disk and memory.
- **Software:** Local3D’s Python/uv environment, MLX model path and Blender. Prompt-to-image and alternative model routes are optional.
- **Platforms:** Apple Silicon is the documented optimization target. The author reports testing the headless Blender format route on Mac.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/crafter-station/local3d/blob/main/LICENSE) [Source 2](https://github.com/crafter-station/local3d/blob/main/README.md)

- **Code:** MIT
- **Weights:** Review the selected mesh provider and optional image-model license individually. They have distinct terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local inference and exports use device compute and checkpoint storage. External providers or models can have separate charges.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/crafter-station/local3d/blob/main/README.md)

### Limitations

Single-view input can hide geometry or confuse materials. Inspect the unseen side and verify topology before handing a generated prop to production. [Source 1](https://github.com/crafter-station/local3d/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/crafter-station/local3d)
- [Documentation](https://github.com/crafter-station/local3d/blob/main/README.md)

## TouchDesigner OpenCV OSC pose bridge

Physical, robotic & kinetic installations · Performance, projection & stage media · Interactive, immersive & live media

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Drive a live image element or point drawing from a visitor’s body pose in a small audiovisual patch.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/LICENSE)
- **Creative results · documented:** The source walks through a camera window that shows its pose landmarks and a receiving patch that draws the matched points. It explains the reason for using a separate Python environment. [Source](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT project code, MediaPipe model assets and the required proprietary host have separate terms. The inference and OSC route uses local resources. TouchDesigner licensing depends on the receiving environment. [Source](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)

The example is a narrow bridge from landmark values to a patch. Calibrate camera occlusion, model behavior, and timing for the installation. Source and documentation review.

### How it uses AI

MediaPipe runs learned pose-landmark inference in a Python process with OpenCV. A separate OSC stream hands coordinates to a documented TouchDesigner example patch. [Source](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)

### Introduction

MediaPipe runs learned pose-landmark inference in a Python process with OpenCV. A separate OSC stream hands coordinates to a documented TouchDesigner example patch. [Source 1](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)

### What it is good for

Drive a live image element or point drawing from a visitor’s body pose in a small audiovisual patch. [Source 1](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)

### Demo & examples

The source walks through a camera window that shows its pose landmarks and a receiving patch that draws the matched points. It explains the reason for using a separate Python environment. [Source 1](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)

1. Prepare a supported camera, Python environment and the documented OpenCV, MediaPipe and python-osc dependencies.
2. Open the project’s example patch in the required TouchDesigner host.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)

1. Set the same OSC port in the two programs and start with a visible camera test.
2. Route several confirmed landmark coordinates to a small drawing or visual parameter.
3. Test response under stage lighting and protect the camera view and local network scope.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)

- **Hardware:** A working webcam is documented. The source gives no minimum resolution, GPU or memory requirement for a finished installation.
- **Software:** Python 3, OpenCV, MediaPipe, python-osc and a separately licensed TouchDesigner setup. The project illustrates a local camera and OSC route.
- **Platforms:** The examples describe terminal-based setup and a TouchDesigner-dependent receiving stage. Confirm package support for the target OS.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/LICENSE) [Source 2](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT project code, MediaPipe model assets and the required proprietary host have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The inference and OSC route uses local resources. TouchDesigner licensing depends on the receiving environment.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)

### Limitations

The example is a narrow bridge from landmark values to a patch. Calibrate camera occlusion, model behavior, and timing for the installation. [Source 1](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC)
- [Documentation](https://github.com/cronin4392/TouchDesigner-OpenCV-OSC/blob/main/README.md)

## Signal Bloom

Physical, robotic & kinetic installations · Performance, projection & stage media · Interactive, immersive & live media

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Build a live tunnel scene combining audio-reactive code and a locally generated visual element.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the current complete AGPL v3 grant and the project copyright and AGPL-3.0-only notice. The network-use and distribution obligations apply to the software. Models and performance assets have separate terms. [Source](https://github.com/cmansanarez/signal-bloom-public/blob/main/LICENSE)
- **Creative results · documented:** Source materials illustrate the tunnel, hot-reloaded sketches and an optional generative setup. The intended performance and AI preparation steps are documented separately. [Source](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** AGPL-3.0-only covers the software. FLUX, ComfyUI components and performance media have independent terms. The documented model path uses local compute and initial asset downloads. Hosted services are outside this scoped route. [Source](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)

Review every sketch as code and rehearse model timing before a live show. Current support and confidence apply to the documented local workflow. Source and documentation review.

### How it uses AI

The artist’s project connects Hydra and a Three.js performance scene to an optional ComfyUI/FLUX generation stage. Performer prompts can produce new visual forms inside the live piece. [Source](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)

### Introduction

The artist’s project connects Hydra and a Three.js performance scene to an optional ComfyUI/FLUX generation stage. Performer prompts can produce new visual forms inside the live piece. [Source 1](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)

### What it is good for

Build a live tunnel scene combining audio-reactive code and a locally generated visual element. [Source 1](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)

### Demo & examples

Source materials illustrate the tunnel, hot-reloaded sketches and an optional generative setup. The intended performance and AI preparation steps are documented separately. [Source 1](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)

1. Set up the documented Node-based visual environment and review the local sketch source.
2. Use the project’s model guide to configure the optional ComfyUI route and select the documented model files.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)

1. Choose a local sketch and adjust it with a short audio test.
2. Generate a single source for the AI layer and inspect how it responds in the scene before a performance.
3. Save the tested sketch, model and controls for a repeatable rehearsal.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)

- **Hardware:** The author estimates about 15 GB for model assets and recommends at least 12 GB of GPU memory for the named generation route. The base visuals have separate requirements.
- **Software:** Node/browser application and Hydra sketch code, plus ComfyUI and matching FLUX weights for this specific AI workflow.
- **Platforms:** The source identifies Chrome for rehearsal and a local application server. Model and GPU platform support depend on the chosen local setup.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/cmansanarez/signal-bloom-public/blob/main/LICENSE) [Source 2](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)

- **Code:** AGPL-3.0-only
- **Weights:** AGPL-3.0-only covers the software. FLUX, ComfyUI components and performance media have independent terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The documented model path uses local compute and initial asset downloads. Hosted services are outside this scoped route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)

### Limitations

Review every sketch as code and rehearse model timing before a live show. Current support and confidence apply to the documented local workflow. [Source 1](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/cmansanarez/signal-bloom-public)
- [Documentation](https://github.com/cmansanarez/signal-bloom-public/blob/main/README.md)

## RNNoise

Audio, music & voice · Performance, projection & stage media · Editing, captions & post-production

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Evaluate neural speech cleanup on a short dialogue reference before using a compatible plug-in or recording tool.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the full BSD 3-Clause code grant, its contributor copyright notices, redistribution and non-endorsement conditions and the warranty and liability disclaimer. Model and training materials have independent terms. [Source](https://github.com/xiph/rnnoise/blob/main/COPYING)
- **Creative results · documented:** The project documents a versioned listening demo and a small CLI example. Its reference demo reads mono 48 kHz raw signed 16-bit PCM and produces the same raw format. [Source](https://github.com/xiph/rnnoise/blob/main/README)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/xiph/rnnoise/blob/main/README)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/xiph/rnnoise/releases/tag/v0.2)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The software uses BSD 3-Clause. Review model artifacts and any custom training data separately. Local speech enhancement uses device resources. Optional model downloads or custom training add independent costs. [Source](https://github.com/xiph/rnnoise/blob/main/README)

The example expects raw PCM. Noise suppression can alter ambience and some speech characteristics, so compare short references before production. Source and documentation review.

### How it uses AI

The library uses a compact recurrent model to suppress noise in speech. Its example binary supports testing an intended input format without an external inference service. [Source](https://github.com/xiph/rnnoise/blob/main/README)

### Introduction

The library uses a compact recurrent model to suppress noise in speech. Its example binary supports testing an intended input format without an external inference service. [Source 1](https://github.com/xiph/rnnoise/blob/main/README)

### What it is good for

Evaluate neural speech cleanup on a short dialogue reference before using a compatible plug-in or recording tool. [Source 1](https://github.com/xiph/rnnoise/blob/main/README)

### Demo & examples

The project documents a versioned listening demo and a small CLI example. Its reference demo reads mono 48 kHz raw signed 16-bit PCM and produces the same raw format. [Source 1](https://github.com/xiph/rnnoise/blob/main/README)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/xiph/rnnoise/blob/main/README)

1. Choose the documented source build or an official integration for the target host.
2. For the reference CLI, read the build and model-supply instructions and prepare the specific raw PCM format.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/xiph/rnnoise/blob/main/README)

1. Export a short authorized 48 kHz voice sample to raw PCM for the scoped test.
2. Apply the documented offline reference route and compare the decoded signal against the original.
3. Inspect speech consonants and residual room noise at matched loudness.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/xiph/rnnoise/blob/main/README)

- **Hardware:** The project documents a lightweight local route but no universal host-level system minimum.
- **Software:** C build and selected model assets for the reference code. A receiving editor or plug-in uses separate packaging and settings.
- **Platforms:** Build portability and host support depend on the compiler, package and integration. Check the actual target route.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/xiph/rnnoise/blob/main/COPYING) [Source 2](https://github.com/xiph/rnnoise/blob/main/README)

- **Code:** BSD-3-Clause
- **Weights:** The software uses BSD 3-Clause. Review model artifacts and any custom training data separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local speech enhancement uses device resources. Optional model downloads or custom training add independent costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/xiph/rnnoise/blob/main/README)

### Limitations

The example expects raw PCM. Noise suppression can alter ambience and some speech characteristics, so compare short references before production. [Source 1](https://github.com/xiph/rnnoise/blob/main/README)

### Get the tool

- [Repository](https://github.com/xiph/rnnoise)
- [Documentation](https://github.com/xiph/rnnoise/blob/main/README)

## TxFrames

VFX, compositing & relighting · Editing, captions & post-production · Video, animation & film

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Compare estimated intermediate frames on a short slow-motion or frame-rate-conversion shot.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the entire Apache 2.0 grant, including copyright and patent permissions, redistribution, notices and warranty limits. The appended terms are the project’s standard grant application notice. Dependencies have separate terms. [Source](https://github.com/TapticDev/TxFrames/blob/main/LICENSE)
- **Creative results · documented:** The repository includes a Python application and usage documentation for frame multiplication and slow motion. The README leaves the packaged Windows route ambiguous. [Source](https://github.com/TapticDev/TxFrames/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/TapticDev/TxFrames/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/TapticDev/TxFrames/releases/tag/v1.0.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The captured complete Apache license covers the application code. The reviewed sources do not establish terms for every interpolation weight. Local hardware and storage are required. There is no documented hosted inference dependency for this route. [Source](https://github.com/TapticDev/TxFrames/blob/main/README.md)

Frame interpolation can distort fast movement and introduce ghosting. Slow-motion audio and actual package availability need separate checks. Source and documentation review.

### How it uses AI

The Windows source calls an ONNX interpolation model to predict additional frames, with distinct model-size and playback-rate choices. [Source](https://github.com/TapticDev/TxFrames/blob/main/README.md)

### Introduction

The Windows source calls an ONNX interpolation model to predict additional frames, with distinct model-size and playback-rate choices. [Source 1](https://github.com/TapticDev/TxFrames/blob/main/README.md)

### What it is good for

Compare estimated intermediate frames on a short slow-motion or frame-rate-conversion shot. [Source 1](https://github.com/TapticDev/TxFrames/blob/main/README.md)

### Demo & examples

The repository includes a Python application and usage documentation for frame multiplication and slow motion. The README leaves the packaged Windows route ambiguous. [Source 1](https://github.com/TapticDev/TxFrames/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/TapticDev/TxFrames/blob/main/README.md)

1. Review the current release assets and use the documented Python 3.10+ source route if the expected package is absent.
2. Prepare the project’s ONNX Runtime DirectML and FFmpeg setup on a suitable Windows machine.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/TapticDev/TxFrames/blob/main/README.md)

1. Use a short shot with predictable motion and select a 2× route.
2. Inspect temporal artifacts at occlusions and cuts, then choose the intended output frame rate and codec.
3. Check audio handling when comparing slow-motion output.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/TapticDev/TxFrames/blob/main/README.md)

- **Hardware:** DirectML acceleration depends on the Windows GPU and driver. The docs give no universal memory or storage minimum.
- **Software:** Python 3.10+ for the source build, compatible ONNX Runtime with DirectML and FFmpeg. The model artifact terms still need review.
- **Platforms:** Windows 10/11 x64 is documented. The README heading describes the binary route as coming soon, even though numbered release metadata exists.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/TapticDev/TxFrames/blob/main/LICENSE) [Source 2](https://github.com/TapticDev/TxFrames/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** The captured complete Apache license covers the application code. The reviewed sources do not establish terms for every interpolation weight.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local hardware and storage are required. There is no documented hosted inference dependency for this route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/TapticDev/TxFrames/blob/main/README.md)

### Limitations

Frame interpolation can distort fast movement and introduce ghosting. Slow-motion audio and actual package availability need separate checks. [Source 1](https://github.com/TapticDev/TxFrames/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/TapticDev/TxFrames)
- [Documentation](https://github.com/TapticDev/TxFrames/blob/main/README.md)

## Serpent

Photography, restoration & color · Model-assisted photo selection and media asset retrieval · Archives, media restoration & collections

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Catalog a small mixed-media reference collection and review AI-assisted descriptions before using labels for asset selection.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/dolag233/Serpent/blob/main/LICENSE)
- **Creative results · documented:** The Chinese source shows the asset library and describes tags, ratings, descriptions, and separate search and sync options. [Source](https://github.com/dolag233/Serpent/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/dolag233/Serpent/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/dolag233/Serpent/releases/tag/v0.3.9)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT applies to the app code. Bundled FFmpeg, OpenImageIO, ufbx and media assets have independent notices. Model provider terms depend on configuration. Local libraries use disk and compute. WebDAV and configured AI services may introduce separate access or cost. [Source](https://github.com/dolag233/Serpent/blob/main/README.md)

Inspect suggested descriptions for errors or unwanted disclosure. The source explicitly labels semantic search experimental, separate from the core cataloging workflow. Source and documentation review.

### How it uses AI

The application includes AI analysis for image, video and 3D media and a separately labeled experimental semantic search route. [Source](https://github.com/dolag233/Serpent/blob/main/README.md)

### Introduction

The application includes AI analysis for image, video and 3D media and a separately labeled experimental semantic search route. [Source 1](https://github.com/dolag233/Serpent/blob/main/README.md)

### What it is good for

Catalog a small mixed-media reference collection and review AI-assisted descriptions before using labels for asset selection. [Source 1](https://github.com/dolag233/Serpent/blob/main/README.md)

### Demo & examples

The Chinese source shows the asset library and describes tags, ratings, descriptions, and separate search and sync options. [Source 1](https://github.com/dolag233/Serpent/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/dolag233/Serpent/blob/main/README.md)

1. Use the author’s official package for the documented platform. Check the version and published distribution details.
2. Make a test library with copies of authorized media and choose the relevant AI analysis backend.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/dolag233/Serpent/blob/main/README.md)

1. Import a small folder with images and a few videos or 3D references.
2. Review suggested descriptions alongside ordinary ratings and tags, then search for a known asset.
3. Confirm library locations and metadata export or sync needs before working on an existing archive.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/dolag233/Serpent/blob/main/README.md)

- **Hardware:** Minimum RAM and AI requirements are unspecified for a representative media library. Preview, model and indexing costs depend on media and setup.
- **Software:** Platform-targeted package or documented Node 24.15.0 development environment. Media tools and AI providers are separate components.
- **Platforms:** The current docs describe macOS arm64, Win x64 and Linux distributions, with Linux FUSE/media dependencies and Wayland limitations.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/dolag233/Serpent/blob/main/LICENSE) [Source 2](https://github.com/dolag233/Serpent/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT applies to the app code. Bundled FFmpeg, OpenImageIO, ufbx and media assets have independent notices. Model provider terms depend on configuration.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local libraries use disk and compute. WebDAV and configured AI services may introduce separate access or cost.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/dolag233/Serpent/blob/main/README.md)

### Limitations

Inspect suggested descriptions for errors or unwanted disclosure. The source explicitly labels semantic search experimental, separate from the core cataloging workflow. [Source 1](https://github.com/dolag233/Serpent/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/dolag233/Serpent)
- [Documentation](https://github.com/dolag233/Serpent/blob/main/README.md)

## Scriveno

Creative publishing & presentation · Storyboarding, narrative & comics

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Develop a revised chapter draft with scoped story notes, critique and an editable manuscript handoff.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/hannsxpeter/scriveno/blob/main/LICENSE)
- **Creative results · documented:** The authors document a short proof path through a sample project, including draft, review and save. They identify Claude Code as the reference runtime. [Source](https://github.com/hannsxpeter/scriveno/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/hannsxpeter/scriveno/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/hannsxpeter/scriveno/releases/tag/v4.0.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT software terms are separate from agent terms and rights in source material and generated prose. Local commands use local resources. The selected agent/model may require a separate account or service charge. [Source](https://github.com/hannsxpeter/scriveno/blob/main/README.md)

Check voice consistency, facts and retained editorial intent. A supported installer does not verify the full creative workflow on every host. Source and documentation review.

### How it uses AI

Scriveno provides model-agent protocols and concrete manuscript/status tooling for planning, drafting and revising text. CLI state and prompts are part of the same project structure. [Source](https://github.com/hannsxpeter/scriveno/blob/main/README.md)

### Introduction

Scriveno provides model-agent protocols and concrete manuscript/status tooling for planning, drafting and revising text. CLI state and prompts are part of the same project structure. [Source 1](https://github.com/hannsxpeter/scriveno/blob/main/README.md)

### What it is good for

Develop a revised chapter draft with scoped story notes, critique and an editable manuscript handoff. [Source 1](https://github.com/hannsxpeter/scriveno/blob/main/README.md)

### Demo & examples

The authors document a short proof path through a sample project, including draft, review and save. They identify Claude Code as the reference runtime. [Source 1](https://github.com/hannsxpeter/scriveno/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/hannsxpeter/scriveno/blob/main/README.md)

1. Use the published package and supported Node.js version.
2. Select a documented agent host and review its commands and project layout before installing the authoring workflow.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/hannsxpeter/scriveno/blob/main/README.md)

1. Start from an original short outline and set the editorial constraints.
2. Run the documented proof route for one scene, then inspect edits and provenance before saving.
3. Export or retain the editable manuscript according to the publishing workflow.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/hannsxpeter/scriveno/blob/main/README.md)

- **Hardware:** Minimum workstation resources are unspecified. Model requirements depend on the agent runtime.
- **Software:** Node.js 20+ and a supported documented agent environment. Other publishing and rendering dependencies vary by output.
- **Platforms:** Multiple installer targets are documented, with Claude Code specified as the reference runtime. Host feature equivalence is unverified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/hannsxpeter/scriveno/blob/main/LICENSE) [Source 2](https://github.com/hannsxpeter/scriveno/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT software terms are separate from agent terms and rights in source material and generated prose.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local commands use local resources. The selected agent/model may require a separate account or service charge.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/hannsxpeter/scriveno/blob/main/README.md)

### Limitations

Check voice consistency, facts and retained editorial intent. A supported installer does not verify the full creative workflow on every host. [Source 1](https://github.com/hannsxpeter/scriveno/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/hannsxpeter/scriveno)
- [Documentation](https://github.com/hannsxpeter/scriveno/blob/main/README.md)

## AI-Based Automated Fabric Inspection

Fashion, textiles & wearable media · Fabric, garment and sewing-pattern generation · Photogrammetry, scanning & neural rendering

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Test a camera-based pre-cutting review on sample fabric and compare detected defects to human annotations.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/LICENSE)
- **Creative results · documented:** The author describes a Raspberry Pi, camera and TensorFlow route and reports a hardware demonstration. Model quality across unseen textiles is still open. [Source](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Review the fabric dataset, supplied weights and optional hardware documentation separately from the MIT software grant. The visual path uses local compute and camera hardware. Specialized peripherals add separate costs if used. [Source](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)

Repeating weave, folds and lighting can create false detections. Independently verify the target material and avoid inferring machine-control readiness. Source and documentation review.

### How it uses AI

The cited project uses a vision model to flag textile defects from camera frames, with optional edge-machine handling separated from the visual inspection. [Source](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)

### Introduction

The cited project uses a vision model to flag textile defects from camera frames, with optional edge-machine handling separated from the visual inspection. [Source 1](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)

### What it is good for

Test a camera-based pre-cutting review on sample fabric and compare detected defects to human annotations. [Source 1](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)

### Demo & examples

The author describes a Raspberry Pi, camera and TensorFlow route and reports a hardware demonstration. Model quality across unseen textiles is still open. [Source 1](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)

1. Read the source and model requirements for the project’s camera and Raspberry Pi setup.
2. Review the sample model and training conditions. Start with offline images rather than the optional automation route.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)

1. Make a small image set with known textile defects and consistent light.
2. Run the documented visual workflow and compare flagged regions with human annotations.
3. Plot misses and false detections before using inferred labels for cutting decisions.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)

- **Hardware:** The source documents a Pi 5 with 8 GB and a Pi Camera Module V2. This describes the reported test hardware.
- **Software:** Python/TensorFlow/OpenCV environment and the selected model and image inputs. Automation peripherals are outside this visual scope.
- **Platforms:** The published edge example uses Raspberry Pi. Recheck alternative platforms and fabric results using actual model and camera support.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/LICENSE) [Source 2](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)

- **Code:** MIT
- **Weights:** Review the fabric dataset, supplied weights and optional hardware documentation separately from the MIT software grant.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The visual path uses local compute and camera hardware. Specialized peripherals add separate costs if used.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)

### Limitations

Repeating weave, folds and lighting can create false detections. Independently verify the target material and avoid inferring machine-control readiness. [Source 1](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Swaraj-Rajesh/fabric-inspection-ai)
- [Documentation](https://github.com/Swaraj-Rajesh/fabric-inspection-ai/blob/main/README.md)

## Media Archive Pipeline

Archives, media restoration & collections · Data art & scientific visualization

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Index a small collection of permissioned video references for semantic retrieval and reproducible archive review.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/LICENSE)
- **Creative results · documented:** The source includes schema and retrieval examples, plus audit and incremental-update steps. Its documented corpus-size examples describe the maintainer’s own conditions. [Source](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Check embedding weights, media source conditions and redistribution rights separately from the MIT scripts. The index and archive use local disk, compute and initial model transfer. Networked source terms apply independently. [Source](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)

Preserve originals and provenance. Retrieval performance and decodability vary with model, metadata coverage and source formats. Source and documentation review.

### How it uses AI

The Chinese project documents a staged media pipeline with SQLite provenance and dense semantic embeddings via FastEmbed for searchable media metadata. [Source](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)

### Introduction

The Chinese project documents a staged media pipeline with SQLite provenance and dense semantic embeddings via FastEmbed for searchable media metadata. [Source 1](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)

### What it is good for

Index a small collection of permissioned video references for semantic retrieval and reproducible archive review. [Source 1](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)

### Demo & examples

The source includes schema and retrieval examples, plus audit and incremental-update steps. Its documented corpus-size examples describe the maintainer’s own conditions. [Source 1](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)

1. Prepare the documented local Python and FFmpeg dependencies. Use only the optional browser dependencies needed for approved input routes.
2. Choose a local media folder and the cited embedding model. Retain original sources and metadata.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)

1. Run the documented planning and indexing stages on a handful of authorized files.
2. Review SQLite records and search matching titles or descriptions with known terms.
3. Check file-versus-index consistency before implementing a larger archive.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)

- **Hardware:** The source provides an example estimate for roughly one thousand 720p items. Capacity depends on selected duration, codec and derived samples.
- **Software:** Python environment, FFmpeg and optional browser or parsing components. The cited small Chinese embedding model is a separate artifact.
- **Platforms:** The project documents local setup and discusses Windows-specific codec/path behavior. Cross-platform reproduction remains unverified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/LICENSE) [Source 2](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)

- **Code:** MIT
- **Weights:** Check embedding weights, media source conditions and redistribution rights separately from the MIT scripts.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The index and archive use local disk, compute and initial model transfer. Networked source terms apply independently.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)

### Limitations

Preserve originals and provenance. Retrieval performance and decodability vary with model, metadata coverage and source formats. [Source 1](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/geo-bjwlxylkj/media-archive-pipeline)
- [Documentation](https://github.com/geo-bjwlxylkj/media-archive-pipeline/blob/main/README.md)

## llamadart

Mobile, edge & on-device creation · Browser tools & web media · Computational art & creative coding

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype caption-assisted playback or model-guided creative text in a Dart or Flutter media interface.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/leehack/llamadart/blob/main/LICENSE)
- **Creative results · documented:** The author documents native and web paths, specific real-time speech model families and an explicit experimental Web route. [Source](https://github.com/leehack/llamadart/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/leehack/llamadart/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/leehack/llamadart/releases/tag/v0.23.1)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT library code, backend runtimes and model artifacts carry separate terms. Native scoped inference uses local compute after setup. Model distribution and optional web routes have distinct requirements. [Source](https://github.com/leehack/llamadart/blob/main/README.md)

Model format, runtime compatibility and live caption performance depend on the platform. The assessed native route should be checked on its receiving device. Source and documentation review.

### How it uses AI

The library runs GGUF and LiteRT-LM models on native targets, with documented streaming text and selected live or incremental recognition adapters. [Source](https://github.com/leehack/llamadart/blob/main/README.md)

### Introduction

The library runs GGUF and LiteRT-LM models on native targets, with documented streaming text and selected live or incremental recognition adapters. [Source 1](https://github.com/leehack/llamadart/blob/main/README.md)

### What it is good for

Prototype caption-assisted playback or model-guided creative text in a Dart or Flutter media interface. [Source 1](https://github.com/leehack/llamadart/blob/main/README.md)

### Demo & examples

The author documents native and web paths, specific real-time speech model families and an explicit experimental Web route. [Source 1](https://github.com/leehack/llamadart/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/leehack/llamadart/blob/main/README.md)

1. Select the relevant Dart/Flutter and model backend versions.
2. Follow the per-platform native archive setup and supply the compatible model bundle.
3. Choose the documented opt-in live ASR path if the project needs it.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/leehack/llamadart/blob/main/README.md)

1. Build a small recognition or creative-text example from a permissioned sample clip.
2. Observe partial updates and inspect the final outputs against the original input.
3. Measure the target device’s load and mark supported scope in the prototype.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/leehack/llamadart/blob/main/README.md)

- **Hardware:** Model-specific compute and storage vary. The sources describe selected CPU and GPU runtime choices without a universal hardware minimum.
- **Software:** Dart/Flutter, a supported llama.cpp or LiteRT-LM target, and the chosen compatible model. Some platform targets fetch runtime archives during first build.
- **Platforms:** The project documents Android, iOS, macOS, Windows and Linux native routes and labels web experimental. Apple deployment targets vary by route.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/leehack/llamadart/blob/main/LICENSE) [Source 2](https://github.com/leehack/llamadart/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT library code, backend runtimes and model artifacts carry separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Native scoped inference uses local compute after setup. Model distribution and optional web routes have distinct requirements.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/leehack/llamadart/blob/main/README.md)

### Limitations

Model format, runtime compatibility and live caption performance depend on the platform. The assessed native route should be checked on its receiving device. [Source 1](https://github.com/leehack/llamadart/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/leehack/llamadart)
- [Documentation](https://github.com/leehack/llamadart/blob/main/README.md)

## Noise Suppression for Voice

Audio, music & voice · Performance, projection & stage media · Editing, captions & post-production

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Reduce steady background noise on one live speech channel before recording or streaming.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU grant and compared its operative terms, warranty, liability and standard application appendix to the retained reference. Separate weights, media, plug-ins and services may have their own terms. [Source](https://github.com/werman/noise-suppression-for-voice/blob/master/LICENSE)
- **Creative results · documented:** The author documents the plug-in and reports listening observations for stationary noise and louder transient sounds. The linked RNNoise work explains the reference model. [Source](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source](https://people.xiph.org/~jm/demo/rnnoise/)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source](https://people.xiph.org/~jm/demo/rnnoise/)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/werman/noise-suppression-for-voice/releases/tag/v1.22)
- **Independent use · verified:** An independent operator reports using the release plug-in for live voice and observed robotic sound or delays during extended sessions. They described different consonant behavior with a prerelease. [Source](https://github.com/werman/noise-suppression-for-voice/issues/245)
- **Models, services and costs · documented:** The software grant and RNNoise distribution terms were checked separately at the project level. Check any added host or custom model separately. The plug-in’s scoped route runs locally and uses no per-clip hosted API. [Source](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source](https://people.xiph.org/~jm/demo/rnnoise/)

Aggressive suppression can affect speech and room tone. Some hosts handle reported latency differently, especially when settings change. Source and documentation review. For live use, compare sound and delay after an extended rehearsal. The cited report describes alterations to some consonants in a prerelease.

### How it uses AI

This multi-format audio plug-in wraps the RNNoise neural speech denoiser and exposes voice-activity, grace-period and blend controls to the supported host. [Source](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source](https://people.xiph.org/~jm/demo/rnnoise/)

### Introduction

This multi-format audio plug-in wraps the RNNoise neural speech denoiser and exposes voice-activity, grace-period and blend controls to the supported host. [Source 1](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source 2](https://people.xiph.org/~jm/demo/rnnoise/)

### What it is good for

Reduce steady background noise on one live speech channel before recording or streaming. [Source 1](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source 2](https://people.xiph.org/~jm/demo/rnnoise/)

### Demo & examples

The author documents the plug-in and reports listening observations for stationary noise and louder transient sounds. The linked RNNoise work explains the reference model. [Source 1](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source 2](https://people.xiph.org/~jm/demo/rnnoise/)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source 2](https://people.xiph.org/~jm/demo/rnnoise/)

1. Select a current release built for your plug-in format and operating system.
2. Prepare a supported host and set the source and project sample rate to 48 kHz.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source 2](https://people.xiph.org/~jm/demo/rnnoise/)

1. Place the plug-in on a recorded or live mic signal and compare it bypassed and enabled.
2. Adjust suppression and grace period for pauses, then check host latency handling before recording.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source 2](https://people.xiph.org/~jm/demo/rnnoise/)

- **Hardware:** Device overhead varies by host and session. The README requires 48 kHz audio and does not specify a universal memory minimum.
- **Software:** A supported VST, LV2, LADSPA or Audio Unit host and the corresponding distribution. The Windows APO route has separate host requirements.
- **Platforms:** The source describes desktop plug-in variants for supported Windows, Linux and macOS hosts. Confirm the exact release/package for your setup.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/werman/noise-suppression-for-voice/blob/master/LICENSE) [Source 2](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source 3](https://people.xiph.org/~jm/demo/rnnoise/)

- **Code:** GPL-3.0
- **Weights:** The software grant and RNNoise distribution terms were checked separately at the project level. Check any added host or custom model separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The plug-in’s scoped route runs locally and uses no per-clip hosted API.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source 2](https://people.xiph.org/~jm/demo/rnnoise/)

### Limitations

Aggressive suppression can affect speech and room tone. Some hosts handle reported latency differently, especially when settings change. For live use, compare sound and delay after an extended rehearsal. The cited report describes alterations to some consonants in a prerelease. [Source 1](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md) [Source 2](https://people.xiph.org/~jm/demo/rnnoise/) [Source 3](https://github.com/werman/noise-suppression-for-voice/issues/245)

### Get the tool

- [Repository](https://github.com/werman/noise-suppression-for-voice)
- [Documentation](https://github.com/werman/noise-suppression-for-voice/blob/master/README.md)

## Asena Relight

VFX, compositing & relighting · Photography, restoration & color · Video, animation & film

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Build a local preview of a replacement light on a short shot using exported matte and depth passes.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU grant and compared its operative terms, warranty, liability and standard application appendix to the retained reference. Separate weights, media, plug-ins and services may have their own terms. [Source](https://github.com/asenavfx/asena-relight/blob/main/LICENSE)
- **Creative results · documented:** The author documents eight passes and shows working routes for its desktop app, Blender add-on and After Effects panel. Different passes need separate inspection. [Source](https://github.com/asenavfx/asena-relight/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/asenavfx/asena-relight/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/asenavfx/asena-relight/releases/tag/v0.1.2)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The core code has a GNU software grant. Review the exact model conversions and host packages independently. Local inference and relighting use local resources. Optional proprietary host software adds its own cost. [Source](https://github.com/asenavfx/asena-relight/blob/main/README.md)

Some lighting inputs are derived estimates. Inspect depth boundaries, moving hair, occlusions and surface changes through the cut. Source and documentation review.

### How it uses AI

The package uses Depth Anything V2 Small and U2-NetP ONNX inference to create depth and alpha estimates, then combines them with other derived passes and a lighting interface. [Source](https://github.com/asenavfx/asena-relight/blob/main/README.md)

### Introduction

The package uses Depth Anything V2 Small and U2-NetP ONNX inference to create depth and alpha estimates, then combines them with other derived passes and a lighting interface. [Source 1](https://github.com/asenavfx/asena-relight/blob/main/README.md)

### What it is good for

Build a local preview of a replacement light on a short shot using exported matte and depth passes. [Source 1](https://github.com/asenavfx/asena-relight/blob/main/README.md)

### Demo & examples

The author documents eight passes and shows working routes for its desktop app, Blender add-on and After Effects panel. Different passes need separate inspection. [Source 1](https://github.com/asenavfx/asena-relight/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/asenavfx/asena-relight/blob/main/README.md)

1. Choose the documented Windows release or matching source setup. Compare the release checksum where listed.
2. For source setup, use Node.js 20+ and the named model files in the engine model directory.
3. Install the optional receiving host add-on only if that workflow is needed.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/asenavfx/asena-relight/blob/main/README.md)

1. Import one short clip with a clear foreground subject.
2. Inspect the alpha and depth outputs, then place a light and compare its falloff and edge stability over frames.
3. Export a brief comparison before adapting the pass set to the production project.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/asenavfx/asena-relight/blob/main/README.md)

- **Hardware:** The documented engine supports CPU or a selected DirectML path. VRAM for a particular footage size is unspecified.
- **Software:** The documented Node engine or Windows packages, and Depth Anything V2 Small FP16 ONNX and U2-NetP. Blender 4.2+ is identified for its add-on. After Effects has separate licensing.
- **Platforms:** The listed desktop release focuses on Windows. Inspect the particular receiving application and model path for other setups.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/asenavfx/asena-relight/blob/main/LICENSE) [Source 2](https://github.com/asenavfx/asena-relight/blob/main/README.md)

- **Code:** GPL-3.0
- **Weights:** The core code has a GNU software grant. Review the exact model conversions and host packages independently.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local inference and relighting use local resources. Optional proprietary host software adds its own cost.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/asenavfx/asena-relight/blob/main/README.md)

### Limitations

Some lighting inputs are derived estimates. Inspect depth boundaries, moving hair, occlusions and surface changes through the cut. [Source 1](https://github.com/asenavfx/asena-relight/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/asenavfx/asena-relight)
- [Documentation](https://github.com/asenavfx/asena-relight/blob/main/README.md)

## Agent Storyboard

Storyboarding, narrative & comics · Editing, captions & post-production · Video, animation & film

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Draft and approve a short video storyboard with editable shot, dialogue and asset records.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Yuuhann1999/agent-storyboard/blob/main/LICENSE)
- **Creative results · documented:** The bilingual materials describe reviewing shot records and the optional speech runtime. The source separates the local storyboard editor from generated asset providers. [Source](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Check voice, video and image model terms and accounts independently of the application code. A local storyboard can use local compute. Asset generation can require a separate metered provider. [Source](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)

Scope is a reviewed storyboard and draft audio. Validate clips and subtitle timing before considering a production deliverable. Source and documentation review.

### How it uses AI

The project supplies an agent-connected workbench for model-authored shots, visual-generation requests, voice drafts and alignment with recorded speech. [Source](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)

### Introduction

The project supplies an agent-connected workbench for model-authored shots, visual-generation requests, voice drafts and alignment with recorded speech. [Source 1](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)

### What it is good for

Draft and approve a short video storyboard with editable shot, dialogue and asset records. [Source 1](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)

### Demo & examples

The bilingual materials describe reviewing shot records and the optional speech runtime. The source separates the local storyboard editor from generated asset providers. [Source 1](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)

1. Use the documented local setup or corresponding agent integration route.
2. Select the supported generation and voice backends. Check readiness in the environment checks before a test run.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)

1. Make a small shot list from a two-scene script.
2. Inspect timings and generated assets one shot at a time and revise the descriptions.
3. Export or hand off the approved storyboard and preserve the original narration.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)

- **Hardware:** Requirements depend on the voice, image and video backends. Project-wide RAM and VRAM values are unspecified.
- **Software:** The storyboard workspace, compatible agent and optional FFmpeg/Whisper alignment routes. Additional voice and video providers have their own setup.
- **Platforms:** The source offers specific macOS dependency commands. Confirm which package and agent route supports the target platform.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Yuuhann1999/agent-storyboard/blob/main/LICENSE) [Source 2](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)

- **Code:** MIT
- **Weights:** Check voice, video and image model terms and accounts independently of the application code.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** A local storyboard can use local compute. Asset generation can require a separate metered provider.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)

### Limitations

Scope is a reviewed storyboard and draft audio. Validate clips and subtitle timing before considering a production deliverable. [Source 1](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Yuuhann1999/agent-storyboard)
- [Documentation](https://github.com/Yuuhann1999/agent-storyboard/blob/main/README.md)

## PolyCast

Audio, music & voice · Video, animation & film · Spatial audio & volumetric media

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Create a short animated two-host interview and inspect timed dialogue and camera cues.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/mahamsultana/polycast/blob/main/LICENSE)
- **Creative results · documented:** The author publishes a forty-five-second rendered show and documents using a script and scene config. That example uses Cartesia. [Source](https://github.com/mahamsultana/polycast/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/mahamsultana/polycast/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Review voices, rendered reference images and imported assets on their own terms. The project code license does not establish usage rights in a particular voice. System voices can use local compute. Cartesia and the author’s hosted render service have separate terms and pricing. [Source](https://github.com/mahamsultana/polycast/blob/main/README.md)

Generated shots and lip sync need editing to match dialogue and expressive delivery. Scope applies to the published scripted workflow. Source and documentation review.

### How it uses AI

The tool combines speech-made timing and phoneme or word cues with a Three.js scene. It supports an optional studio voice provider and a separate system-speech route. [Source](https://github.com/mahamsultana/polycast/blob/main/README.md)

### Introduction

The tool combines speech-made timing and phoneme or word cues with a Three.js scene. It supports an optional studio voice provider and a separate system-speech route. [Source 1](https://github.com/mahamsultana/polycast/blob/main/README.md)

### What it is good for

Create a short animated two-host interview and inspect timed dialogue and camera cues. [Source 1](https://github.com/mahamsultana/polycast/blob/main/README.md)

### Demo & examples

The author publishes a forty-five-second rendered show and documents using a script and scene config. That example uses Cartesia. [Source 1](https://github.com/mahamsultana/polycast/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/mahamsultana/polycast/blob/main/README.md)

1. Use the current Node and render dependencies described in the source.
2. Select the documented system voice or separately configure Cartesia. Check browser and FFmpeg readiness.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/mahamsultana/polycast/blob/main/README.md)

1. Enter a brief dialogue in the source script format with two speakers.
2. Add a word-cued camera change or screen panel and render one short section.
3. Listen for pacing and inspect lip sync before rendering the full show.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/mahamsultana/polycast/blob/main/README.md)

- **Hardware:** Headless browser and video encoding performance depends on the machine. A universal GPU/RAM minimum is unspecified.
- **Software:** Node-based script/render route, Three.js, browser renderer and selected voice and encoding dependencies.
- **Platforms:** The README has macOS/Linux and Windows setup directions. System voices and browser binaries depend on the platform.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/mahamsultana/polycast/blob/main/LICENSE) [Source 2](https://github.com/mahamsultana/polycast/blob/main/README.md)

- **Code:** MIT
- **Weights:** Review voices, rendered reference images and imported assets on their own terms. The project code license does not establish usage rights in a particular voice.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** System voices can use local compute. Cartesia and the author’s hosted render service have separate terms and pricing.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/mahamsultana/polycast/blob/main/README.md)

### Limitations

Generated shots and lip sync need editing to match dialogue and expressive delivery. Scope applies to the published scripted workflow. [Source 1](https://github.com/mahamsultana/polycast/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/mahamsultana/polycast)
- [Documentation](https://github.com/mahamsultana/polycast/blob/main/README.md)

## VTuber Stage

Avatars, digital humans & lip sync · Performance, projection & stage media · Games & production pipelines

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Rehearse an interactive character’s short exchange for a visual performance using the documented desktop route.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/livliv-dev/vtuber-stage/blob/main/LICENSE)
- **Creative results · documented:** Author materials show character conversation configuration, real-time voice and a stage interface with integrations. Follow the linked stable or preview documentation for the selected build. [Source](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/livliv-dev/vtuber-stage/releases/tag/v1.0.0-preview.2)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Model, avatar, voice pack and service terms apply separately from the code. Local synthesis uses device resources. Accounts, previews or hosted voice/model services can have separate terms. [Source](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)

One desktop rehearsal does not establish performance for a long show. Review response timing, avatar availability and permitted media use. Source and documentation review.

### How it uses AI

The software connects AI-driven conversation and speech to avatar controls. It provides separate local voice and optional hosted real-time model routes. [Source](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)

### Introduction

The software connects AI-driven conversation and speech to avatar controls. It provides separate local voice and optional hosted real-time model routes. [Source 1](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)

### What it is good for

Rehearse an interactive character’s short exchange for a visual performance using the documented desktop route. [Source 1](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)

### Demo & examples

Author materials show character conversation configuration, real-time voice and a stage interface with integrations. Follow the linked stable or preview documentation for the selected build. [Source 1](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)

1. Choose the official desktop release for the platform or the documented development setup.
2. Set up an authorized avatar and the chosen voice and model. Confirm device and stage-audio routing.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)

1. Load a character and rehearse a short scenario using a small prompt and known audio setup.
2. Compare stage audio, speaking delay and expression behavior before sending a stream.
3. Record a private rehearsal and note the selected conversation and voice backends.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)

- **Hardware:** Device needs vary by voice and model. No universal latency or memory guarantee is established.
- **Software:** The desktop stage, appropriate avatar materials and a compatible voice/model backend. Voicebox, integrated features and account options have separate setup.
- **Platforms:** The README documents macOS and Windows distributions and distinct source build commands.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/livliv-dev/vtuber-stage/blob/main/LICENSE) [Source 2](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** Model, avatar, voice pack and service terms apply separately from the code.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local synthesis uses device resources. Accounts, previews or hosted voice/model services can have separate terms.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)

### Limitations

One desktop rehearsal does not establish performance for a long show. Review response timing, avatar availability and permitted media use. [Source 1](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/livliv-dev/vtuber-stage)
- [Documentation](https://github.com/livliv-dev/vtuber-stage/blob/main/README.md)

## Koetama

Avatars, digital humans & lip sync · Games & production pipelines · Accessible media & assistive creation

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Test local live subtitles for a game-mod rehearsal with positional voice chat.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/AgeOfAlgorithms/koetama/blob/main/LICENSE)
- **Creative results · documented:** The author publishes examples for proximity audio, captions and character conversation, and lists speech models with per-language download sizes. [Source](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/AgeOfAlgorithms/koetama/releases/tag/v0.5.19)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The caption models, translation and optional dialogue providers have separate terms. Local recognition uses local resources. Network transport and hosted optional providers have their own service and cost scope. [Source](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)

Beta and experimental language paths carry separate caveats. Check speech privacy, latency and mod setup for the actual audience. Source and documentation review.

### How it uses AI

The companion app uses on-device speech recognition so a participating player’s voice can produce captions. An optional host model can supply in-character dialogue. [Source](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)

### Introduction

The companion app uses on-device speech recognition so a participating player’s voice can produce captions. An optional host model can supply in-character dialogue. [Source 1](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)

### What it is good for

Test local live subtitles for a game-mod rehearsal with positional voice chat. [Source 1](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)

### Demo & examples

The author publishes examples for proximity audio, captions and character conversation, and lists speech models with per-language download sizes. [Source 1](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)

1. Use the documented release and a supported game/mod connector.
2. Let the selected speech model download on first use and set the microphone and language.
3. Configure an optional character backend separately if that feature is needed.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)

1. Have two consenting participants read short dialogue at different virtual distances.
2. Check caption delay, language and speaker attribution against the audio.
3. Publish only the configured accessibility output you have reviewed.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)

- **Hardware:** The author describes about 0.9 GB of memory for one speech language. Requirements vary with language bundles and game load.
- **Software:** The project client, a supported mod, microphone and selected downloaded speech artifacts. Optional character and translation backends are distinct.
- **Platforms:** The current installation path identifies Windows packages. Treat platform and game-specific integration as scoped to the available release.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/AgeOfAlgorithms/koetama/blob/main/LICENSE) [Source 2](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)

- **Code:** MIT
- **Weights:** The caption models, translation and optional dialogue providers have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local recognition uses local resources. Network transport and hosted optional providers have their own service and cost scope.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)

### Limitations

Beta and experimental language paths carry separate caveats. Check speech privacy, latency and mod setup for the actual audience. [Source 1](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/AgeOfAlgorithms/koetama)
- [Documentation](https://github.com/AgeOfAlgorithms/koetama/blob/main/README.md)

## freesprite

Motion capture & character animation · Games & production pipelines · Images & design

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Build an articulated pixel-art sprite that an AI agent can revise at the part or palette level.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/carnager/freesprite/blob/main/LICENSE)
- **Creative results · documented:** The README and specification describe the part-based model, palette ramps and animation and Godot export surfaces. [Source](https://github.com/carnager/freesprite/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/carnager/freesprite/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Project code is MIT. The agent, rendered sprites, fonts or licensed source references use separate terms. The editor runs locally. Model generation costs depend on the chosen agent and backend. [Source](https://github.com/carnager/freesprite/blob/main/README.md)

Review readable silhouettes, frame timing and palette behavior in the game engine. An agent tool call by itself does not establish a finished character. Source and documentation review.

### How it uses AI

The program gives a model-powered agent explicit MCP operations for drawing keyed-color parts, arranging them in rigs and animating/exporting them. The sprite editor and agent are separate pieces. [Source](https://github.com/carnager/freesprite/blob/main/README.md)

### Introduction

The program gives a model-powered agent explicit MCP operations for drawing keyed-color parts, arranging them in rigs and animating/exporting them. The sprite editor and agent are separate pieces. [Source 1](https://github.com/carnager/freesprite/blob/main/README.md)

### What it is good for

Build an articulated pixel-art sprite that an AI agent can revise at the part or palette level. [Source 1](https://github.com/carnager/freesprite/blob/main/README.md)

### Demo & examples

The README and specification describe the part-based model, palette ramps and animation and Godot export surfaces. [Source 1](https://github.com/carnager/freesprite/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/carnager/freesprite/blob/main/README.md)

1. Build the Rust source or use the documented Arch package route.
2. Connect it to a compatible MCP agent using the command and protocol in the project guide.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/carnager/freesprite/blob/main/README.md)

1. Sketch a character with a head and arm as separate parts.
2. Have the model adjust a palette or pose through the editor operations, then inspect the individual frames.
3. Export a sample animation to the target engine and confirm dimensions and offsets.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/carnager/freesprite/blob/main/README.md)

- **Hardware:** The creator sources do not specify minimum system memory or hardware. Model runtime needs depend on the chosen agent.
- **Software:** Rust build or available packaging, and an MCP-capable client with its own model. The Godot path is an export target.
- **Platforms:** The docs give an Arch packaging example and a general Rust source build. A tested matrix for macOS and Windows is unspecified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/carnager/freesprite/blob/main/LICENSE) [Source 2](https://github.com/carnager/freesprite/blob/main/README.md)

- **Code:** MIT
- **Weights:** Project code is MIT. The agent, rendered sprites, fonts or licensed source references use separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The editor runs locally. Model generation costs depend on the chosen agent and backend.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/carnager/freesprite/blob/main/README.md)

### Limitations

Review readable silhouettes, frame timing and palette behavior in the game engine. An agent tool call by itself does not establish a finished character. [Source 1](https://github.com/carnager/freesprite/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/carnager/freesprite)
- [Documentation](https://github.com/carnager/freesprite/blob/main/README.md)

## Totone Studio

Photography, restoration & color · Images & design · Browser tools & web media

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Use a local-browser neural cutout as an editable mask before color grading a composite.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/averywsc/totone/blob/main/LICENSE)
- **Creative results · documented:** The maintainer documents the AI Studio tab, layer editing and export routes. The browser release material distinguishes model backends and separate PWA install options. [Source](https://github.com/averywsc/totone/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/averywsc/totone/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Checkpoint, font and image assets have separate terms. Review the selected model card before commercial use. The scoped route uses on-device inference and initial asset transfers. Hosting or other services are separate. [Source](https://github.com/averywsc/totone/blob/main/README.md)

Transparent edges, hair and reflections need manual adjustment. Check WebGPU/WASM availability on the receiving machine. Source and documentation review.

### How it uses AI

The image editor runs model-based segmentation and super-resolution inside browser runtimes. The named background-removal workflow stores a cutout as an editable layer mask. [Source](https://github.com/averywsc/totone/blob/main/README.md)

### Introduction

The image editor runs model-based segmentation and super-resolution inside browser runtimes. The named background-removal workflow stores a cutout as an editable layer mask. [Source 1](https://github.com/averywsc/totone/blob/main/README.md)

### What it is good for

Use a local-browser neural cutout as an editable mask before color grading a composite. [Source 1](https://github.com/averywsc/totone/blob/main/README.md)

### Demo & examples

The maintainer documents the AI Studio tab, layer editing and export routes. The browser release material distinguishes model backends and separate PWA install options. [Source 1](https://github.com/averywsc/totone/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/averywsc/totone/blob/main/README.md)

1. Open the official project distribution in a supported browser or use its documented static app route.
2. Select a WebGPU or fallback runtime that supports the chosen model and review its initial downloads.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/averywsc/totone/blob/main/README.md)

1. Import a photo with clear foreground and hair edges.
2. Generate a mask, repair missed areas and change the background on a separate layer.
3. Export a small image or layered result and confirm editability in the target application.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/averywsc/totone/blob/main/README.md)

- **Hardware:** Browser inference and editing a layered image use device memory and GPU or WASM compute. A universal hardware minimum is unspecified.
- **Software:** Modern browser and runtime assets, with RMBG-1.4 or MODNet and separate optional ESRGAN weights depending on operation.
- **Platforms:** The docs list desktop and mobile browser install routes. Check editing and exports on the exact browser and OS.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/averywsc/totone/blob/main/LICENSE) [Source 2](https://github.com/averywsc/totone/blob/main/README.md)

- **Code:** MIT
- **Weights:** Checkpoint, font and image assets have separate terms. Review the selected model card before commercial use.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The scoped route uses on-device inference and initial asset transfers. Hosting or other services are separate.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/averywsc/totone/blob/main/README.md)

### Limitations

Transparent edges, hair and reflections need manual adjustment. Check WebGPU/WASM availability on the receiving machine. [Source 1](https://github.com/averywsc/totone/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/averywsc/totone)
- [Documentation](https://github.com/averywsc/totone/blob/main/README.md)

## Kiru

Emerging & cross-disciplinary creative AI · Audio, music & voice · Editing, captions & post-production

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Cut a short clip sequence to rhythm markers and revisit the result on an editable timeline.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ancestorofthesun/kiru/blob/main/LICENSE)
- **Creative results · documented:** The author publishes the three-workspace application flow and describes media export and version-specific package paths. [Source](https://github.com/ancestorofthesun/kiru/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/ancestorofthesun/kiru/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/ancestorofthesun/kiru/releases/tag/v1.1.3)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Check the exact model and bundled media components separately from the MIT project code. The project’s scoped route uses local compute and model files. Audio source rights remain external. [Source](https://github.com/ancestorofthesun/kiru/blob/main/README.md)

Review the installed software provenance and preserve source media. Beat and cut timing need a human check for the actual track. Source and documentation review.

### How it uses AI

The app combines beat-oriented automation, local model-enabled media editing and an ONNX runtime with multitrack sequencing. [Source](https://github.com/ancestorofthesun/kiru/blob/main/README.md)

### Introduction

The app combines beat-oriented automation, local model-enabled media editing and an ONNX runtime with multitrack sequencing. [Source 1](https://github.com/ancestorofthesun/kiru/blob/main/README.md)

### What it is good for

Cut a short clip sequence to rhythm markers and revisit the result on an editable timeline. [Source 1](https://github.com/ancestorofthesun/kiru/blob/main/README.md)

### Demo & examples

The author publishes the three-workspace application flow and describes media export and version-specific package paths. [Source 1](https://github.com/ancestorofthesun/kiru/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/ancestorofthesun/kiru/blob/main/README.md)

1. Choose the current package for the platform and verify the dependency setup in its instructions.
2. Check whether the official build includes FFmpeg and pick the correct documented model/runtime path.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/ancestorofthesun/kiru/blob/main/README.md)

1. Import a short song and several original clips.
2. Review the generated rhythm placements before moving clips on the multitrack timeline.
3. Export a quick proof and inspect timing and export quality.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/ancestorofthesun/kiru/blob/main/README.md)

- **Hardware:** The hardware path depends on model and ONNX provider. The reviewed guide gives no universal VRAM/RAM floor.
- **Software:** Platform build with FFmpeg and local model runtime. The Windows 10 path lists WebView2, and the source route lists Python 3.10+.
- **Platforms:** The documentation describes Windows, macOS and Linux routes. The Windows author notes that the installer is unsigned.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/ancestorofthesun/kiru/blob/main/LICENSE) [Source 2](https://github.com/ancestorofthesun/kiru/blob/main/README.md)

- **Code:** MIT
- **Weights:** Check the exact model and bundled media components separately from the MIT project code.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The project’s scoped route uses local compute and model files. Audio source rights remain external.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/ancestorofthesun/kiru/blob/main/README.md)

### Limitations

Review the installed software provenance and preserve source media. Beat and cut timing need a human check for the actual track. [Source 1](https://github.com/ancestorofthesun/kiru/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/ancestorofthesun/kiru)
- [Documentation](https://github.com/ancestorofthesun/kiru/blob/main/README.md)

## Clarifica.ai

Accessible media & assistive creation · Browser tools & web media · Accessible live captions and signed media

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Review captions and model-generated image descriptions in a Portuguese-language web-media rehearsal.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the entire Apache 2.0 grant, including copyright and patent permissions, redistribution, notices and warranty limits. The appended terms are the project’s standard grant application notice. Dependencies have separate terms. [Source](https://github.com/eliezer-tavares/clarifica-ai/blob/main/LICENSE)
- **Creative results · documented:** The Portuguese documentation identifies source-tab audio windows and WebVTT or overlay output. It reports tests and sample workflows by feature. [Source](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/eliezer-tavares/clarifica-ai/releases/tag/v2.0.0-comunidade-coc)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Check each weight and platform dependency separately from the extension’s Apache-2.0 license. Local inference uses device resources and initial downloads. The scoped workflow specifies no hosted per-clip service. [Source](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)

Translation and live captions have language and timing limits. Review the extension permissions and supported page types. Source and documentation review.

### How it uses AI

The extension runs local model tasks, including Whisper transcription and browser-tab continuous captions. Its image description and text features use their own model paths. [Source](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)

### Introduction

The extension runs local model tasks, including Whisper transcription and browser-tab continuous captions. Its image description and text features use their own model paths. [Source 1](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)

### What it is good for

Review captions and model-generated image descriptions in a Portuguese-language web-media rehearsal. [Source 1](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)

### Demo & examples

The Portuguese documentation identifies source-tab audio windows and WebVTT or overlay output. It reports tests and sample workflows by feature. [Source 1](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)

1. Use the published version for the supported browser and inspect granted permissions.
2. Choose the relevant feature and allow its documented weight download on first use.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)

1. Open a short authorized media example and start the caption workflow.
2. Compare the original-language output and available translation with manual text.
3. Check people’s names, description accuracy and timed delivery with the intended audience.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)

- **Hardware:** The docs estimate about 865 MB for all model assets collectively and provide per-feature sizes. First-use hardware and speed vary by device.
- **Software:** The extension uses browser APIs and local ONNX/Transformers-style models. Its Chromium caption path documents Chromium 116 or newer.
- **Platforms:** Current docs distinguish Chromium and Firefox packaging and feature differences. Confirm tab-capture support on the chosen browser.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/eliezer-tavares/clarifica-ai/blob/main/LICENSE) [Source 2](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** Check each weight and platform dependency separately from the extension’s Apache-2.0 license.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local inference uses device resources and initial downloads. The scoped workflow specifies no hosted per-clip service.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)

### Limitations

Translation and live captions have language and timing limits. Review the extension permissions and supported page types. [Source 1](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/eliezer-tavares/clarifica-ai)
- [Documentation](https://github.com/eliezer-tavares/clarifica-ai/blob/main/README.md)

## Subquest

Accessible media & assistive creation · Games & production pipelines

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Preview localized game dialogue or an on-screen draft translation in a Windows localization workflow.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU grant and compared its operative terms, warranty, liability and standard application appendix to the retained reference. Separate weights, media, plug-ins and services may have their own terms. [Source](https://github.com/The-Jonas/Subquest/blob/main/LICENSE)
- **Creative results · documented:** The author documents a Windows 0.2.1 release, supported selections and an in-game overlay route. Inspect source and translated text side by side for a short scene. [Source](https://github.com/The-Jonas/Subquest/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/The-Jonas/Subquest/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/The-Jonas/Subquest/releases/tag/v0.2.1)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** OCR language resources, selected model/providers and original game assets have separate terms. Device and service costs follow the chosen translation engine. [Source](https://github.com/The-Jonas/Subquest/blob/main/README.md)

An overlay can miss rapidly changing text and does not create localized game assets. Provider behavior and source fidelity need review. Source and documentation review.

### How it uses AI

The program uses OCR on a selected screen region and a contextual language model to translate text before drawing a separate overlay. [Source](https://github.com/The-Jonas/Subquest/blob/main/README.md)

### Introduction

The program uses OCR on a selected screen region and a contextual language model to translate text before drawing a separate overlay. [Source 1](https://github.com/The-Jonas/Subquest/blob/main/README.md)

### What it is good for

Preview localized game dialogue or an on-screen draft translation in a Windows localization workflow. [Source 1](https://github.com/The-Jonas/Subquest/blob/main/README.md)

### Demo & examples

The author documents a Windows 0.2.1 release, supported selections and an in-game overlay route. Inspect source and translated text side by side for a short scene. [Source 1](https://github.com/The-Jonas/Subquest/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/The-Jonas/Subquest/blob/main/README.md)

1. Use the appropriate Windows release and configure the selected language resources.
2. Set the target model or translation backend and test a single window capture region first.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/The-Jonas/Subquest/blob/main/README.md)

1. Mark the dialogue area rather than the whole screen.
2. Check the recognized source text, then adjust target language and inspect placement and typography.
3. Review recurring names and line breaks across a small sequence.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/The-Jonas/Subquest/blob/main/README.md)

- **Hardware:** GPU-based screen capture is documented. Universal system memory or model requirements are unspecified.
- **Software:** Windows 10 version 1903+ or Windows 11, selected language packs for relevant OCR uses, and a translation backend.
- **Platforms:** The current version is Windows-only in the maintainer’s documentation.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/The-Jonas/Subquest/blob/main/LICENSE) [Source 2](https://github.com/The-Jonas/Subquest/blob/main/README.md)

- **Code:** GPL-3.0
- **Weights:** OCR language resources, selected model/providers and original game assets have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Device and service costs follow the chosen translation engine.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/The-Jonas/Subquest/blob/main/README.md)

### Limitations

An overlay can miss rapidly changing text and does not create localized game assets. Provider behavior and source fidelity need review. [Source 1](https://github.com/The-Jonas/Subquest/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/The-Jonas/Subquest)
- [Documentation](https://github.com/The-Jonas/Subquest/blob/main/README.md)

## Riso Slides

Creative publishing & presentation · Typography, fonts & layout · Vector graphics, illustration & textures

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prepare an editable risograph-inspired slide proof with spot-color layouts and independently licensed imagery.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/LICENSE)
- **Creative results · documented:** The author’s gallery shows the editable PowerPoint export and sample layouts. The current v5.0 distribution includes runtime and dependency references. [Source](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Lanthanums/Risograph-Design-Skill/releases/tag/v5.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The code grant is separate from the fonts, reference designs, generated assets and model terms. The rendering route uses local compute. Agent or model access, fonts and finishing can have separate costs. [Source](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)

The gallery demonstrates a digital treatment. Print-ready ink separations and spot-color reproduction require separate preparation. Source and documentation review.

### How it uses AI

The project gives a model-powered agent design constraints and a reproducible rendering toolchain for producing editable slides and posters with the supplied visual primitives. [Source](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)

### Introduction

The project gives a model-powered agent design constraints and a reproducible rendering toolchain for producing editable slides and posters with the supplied visual primitives. [Source 1](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)

### What it is good for

Prepare an editable risograph-inspired slide proof with spot-color layouts and independently licensed imagery. [Source 1](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)

### Demo & examples

The author’s gallery shows the editable PowerPoint export and sample layouts. The current v5.0 distribution includes runtime and dependency references. [Source 1](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)

1. Use the released source/runtime and the documented Python 3.10+ setup.
2. Configure LibreOffice and the PDF raster backend if using the full preview workflow.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)

1. Give the agent a short narrative and choose a small spot-color palette.
2. Render one slide and inspect editable structure, reading order and color behavior.
3. Open the result in the target editor, refine typographic spacing and export a separate proof.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)

- **Hardware:** The source does not specify universal hardware requirements. Font, browser/raster and rendering needs depend on the edit.
- **Software:** The supported agent and source skill, Python 3.10+ and optional LibreOffice/PDF preview runtime.
- **Platforms:** Use the documented host and preview tools on the intended system. Cross-platform visual consistency is unverified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/LICENSE) [Source 2](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)

- **Code:** MIT
- **Weights:** The code grant is separate from the fonts, reference designs, generated assets and model terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The rendering route uses local compute. Agent or model access, fonts and finishing can have separate costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)

### Limitations

The gallery demonstrates a digital treatment. Print-ready ink separations and spot-color reproduction require separate preparation. [Source 1](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Lanthanums/Risograph-Design-Skill)
- [Documentation](https://github.com/Lanthanums/Risograph-Design-Skill/blob/main/README.md)

## DiffBIR

Photography, restoration & color · Neural film scan, color and reflection recovery

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Compare a diffusion-restored photo crop against the original before applying any archival restoration.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the entire Apache 2.0 grant, including copyright and patent permissions, redistribution, notices and warranty limits. The appended terms are the project’s standard grant application notice. Dependencies have separate terms. [Source](https://github.com/XPixelGroup/DiffBIR/blob/main/LICENSE)
- **Creative results · documented:** The authors publish representative restorations and versioned inference notes. Their examples illustrate different tasks and provide a basis to check texture and hallucinated details. [Source](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/XPixelGroup/DiffBIR/releases/tag/v2.1.0)
- **Independent use · verified:** An independent operator processed their own images containing Chinese and English characters. They reported distorted lettering in the restored output. [Source](https://github.com/XPixelGroup/DiffBIR/issues/181)
- **Models, services and costs · documented:** The software is Apache-licensed. Check the release-specific model and training-data terms independently. The local route uses machine resources and model storage. Hosted demos have their own terms. [Source](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)

The diffusion prior can invent plausible but false detail. Maintain the source image and mark any interpretive restoration or colorization for archival uses. Source and documentation review. Treat text as a high-risk region for generative restoration. The cited firsthand comparison reports distortions in both scripts.

### How it uses AI

The research implementation couples a restoration network with a generative diffusion prior, offering blind restoration and patch-based sampling for degraded inputs. [Source](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)

### Introduction

The research implementation couples a restoration network with a generative diffusion prior, offering blind restoration and patch-based sampling for degraded inputs. [Source 1](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)

### What it is good for

Compare a diffusion-restored photo crop against the original before applying any archival restoration. [Source 1](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)

### Demo & examples

The authors publish representative restorations and versioned inference notes. Their examples illustrate different tasks and provide a basis to check texture and hallucinated details. [Source 1](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)

1. Use the documented environment for the desired CPU, CUDA or MPS path.
2. Obtain the matching v2.1 configuration and checkpoint, then check its separate terms.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)

1. Prepare a crop of a degraded image and protect the original.
2. Run the scoped configuration with documented controls and compare texture, facial detail and composition.
3. Apply any useful settings to a duplicate and retain both versions.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)

- **Hardware:** Resource needs depend on image size and tiling. The project documents multiple device routes, with no universal resource minimum established here.
- **Software:** Python inference environment, selected PyTorch platform and the matching restoration and diffusion weights.
- **Platforms:** Source links include Apple Silicon setup and separate GPU/CPU routes. Confirm dependencies and acceleration for the target system.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/XPixelGroup/DiffBIR/blob/main/LICENSE) [Source 2](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** The software is Apache-licensed. Check the release-specific model and training-data terms independently.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The local route uses machine resources and model storage. Hosted demos have their own terms.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)

### Limitations

The diffusion prior can invent plausible but false detail. Maintain the source image and mark any interpretive restoration or colorization for archival uses. Treat text as a high-risk region for generative restoration. The cited firsthand comparison reports distortions in both scripts. [Source 1](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md) [Source 2](https://github.com/XPixelGroup/DiffBIR/issues/181)

### Get the tool

- [Repository](https://github.com/XPixelGroup/DiffBIR)
- [Documentation](https://github.com/XPixelGroup/DiffBIR/blob/main/README.md)

## StarVector

Vector graphics, illustration & textures · Vector glyph synthesis and scene-text editing · Typography, fonts & layout

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Recover an editable SVG starting point from a simple raster mark, icon or technical diagram.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/joanrod/star-vector/blob/main/LICENSE)
- **Creative results · documented:** The author site shows SVG reconstructions and the repository reports separate benchmark results for fonts, icons, diagrams and other compact vector assets. [Source](https://github.com/joanrod/star-vector/blob/main/README.md) [Source](https://starvector.github.io/) [Source](https://huggingface.co/starvector/starvector-1b-im2svg) [Source](https://huggingface.co/starvector/starvector-8b-im2svg)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/joanrod/star-vector/blob/main/README.md) [Source](https://starvector.github.io/) [Source](https://huggingface.co/starvector/starvector-1b-im2svg) [Source](https://huggingface.co/starvector/starvector-8b-im2svg)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · verified:** An independent operator ran the author’s quick-start inference after setting up an environment and reported a blank white output. [Source](https://github.com/joanrod/star-vector/issues/68)
- **Models, services and costs · documented:** Apache-2.0 applies to the reviewed software. Review the selected Hugging Face model card and the cited StarCoder base and dataset terms for the intended use. The documented inference uses local compute and downloads the selected weights. Hosted compute, if chosen, has its own fees. [Source](https://github.com/joanrod/star-vector/blob/main/README.md) [Source](https://starvector.github.io/) [Source](https://huggingface.co/starvector/starvector-1b-im2svg) [Source](https://huggingface.co/starvector/starvector-8b-im2svg)

The authors scope these image-to-SVG checkpoints to simple graphics such as marks, charts and diagrams. Check path structure and typography by hand and use another documented method for photographs or illustrations. Source and documentation review. Inspect the SVG contents before accepting a render. One independent quick-start run produced a blank preview, and its cause and applicability to other configurations remain unresolved.

### How it uses AI

The vision-language model interprets the raster input and emits SVG code with shapes and paths. The published image-to-SVG route offers 1B and 8B checkpoints. [Source](https://github.com/joanrod/star-vector/blob/main/README.md) [Source](https://starvector.github.io/) [Source](https://huggingface.co/starvector/starvector-1b-im2svg) [Source](https://huggingface.co/starvector/starvector-8b-im2svg)

### Introduction

The vision-language model interprets the raster input and emits SVG code with shapes and paths. The published image-to-SVG route offers 1B and 8B checkpoints. [Source 1](https://github.com/joanrod/star-vector/blob/main/README.md) [Source 2](https://starvector.github.io/) [Source 3](https://huggingface.co/starvector/starvector-1b-im2svg) [Source 4](https://huggingface.co/starvector/starvector-8b-im2svg)

### What it is good for

Recover an editable SVG starting point from a simple raster mark, icon or technical diagram. [Source 1](https://github.com/joanrod/star-vector/blob/main/README.md) [Source 2](https://starvector.github.io/) [Source 3](https://huggingface.co/starvector/starvector-1b-im2svg) [Source 4](https://huggingface.co/starvector/starvector-8b-im2svg)

### Demo & examples

The author site shows SVG reconstructions and the repository reports separate benchmark results for fonts, icons, diagrams and other compact vector assets. [Source 1](https://github.com/joanrod/star-vector/blob/main/README.md) [Source 2](https://starvector.github.io/) [Source 3](https://huggingface.co/starvector/starvector-1b-im2svg) [Source 4](https://huggingface.co/starvector/starvector-8b-im2svg)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/joanrod/star-vector/blob/main/README.md) [Source 2](https://starvector.github.io/) [Source 3](https://huggingface.co/starvector/starvector-1b-im2svg) [Source 4](https://huggingface.co/starvector/starvector-8b-im2svg)

1. Use the repository’s documented local Python 3.11.3 environment and package setup.
2. Review the selected image-to-SVG checkpoint and its dependencies, then use the local checkout with a documented bundled example.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/joanrod/star-vector/blob/main/README.md) [Source 2](https://starvector.github.io/) [Source 3](https://huggingface.co/starvector/starvector-1b-im2svg) [Source 4](https://huggingface.co/starvector/starvector-8b-im2svg)

1. Begin with a permitted high-contrast icon or diagram.
2. Save the generated SVG and check it in a vector editor. Compare editable elements, alignment, text and stroke joins with the reference.
3. Correct geometry and substitute properly licensed text or type assets before delivery.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/joanrod/star-vector/blob/main/README.md) [Source 2](https://starvector.github.io/) [Source 3](https://huggingface.co/starvector/starvector-1b-im2svg) [Source 4](https://huggingface.co/starvector/starvector-8b-im2svg)

- **Hardware:** The documented inference example calls CUDA. A common RAM, VRAM or storage minimum for both checkpoint sizes is not documented.
- **Software:** Documented Python 3.11.3 environment, the repository package, a CUDA-capable PyTorch setup, and the matching checkpoint.
- **Platforms:** The example targets a local CUDA workflow. The cited documentation does not establish equivalent Apple Metal or Windows support.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/joanrod/star-vector/blob/main/LICENSE) [Source 2](https://github.com/joanrod/star-vector/blob/main/README.md) [Source 3](https://starvector.github.io/) [Source 4](https://huggingface.co/starvector/starvector-1b-im2svg) [Source 5](https://huggingface.co/starvector/starvector-8b-im2svg)

- **Code:** Apache-2.0
- **Weights:** Apache-2.0 applies to the reviewed software. Review the selected Hugging Face model card and the cited StarCoder base and dataset terms for the intended use.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The documented inference uses local compute and downloads the selected weights. Hosted compute, if chosen, has its own fees.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/joanrod/star-vector/blob/main/README.md) [Source 2](https://starvector.github.io/) [Source 3](https://huggingface.co/starvector/starvector-1b-im2svg) [Source 4](https://huggingface.co/starvector/starvector-8b-im2svg)

### Limitations

The authors scope these image-to-SVG checkpoints to simple graphics such as marks, charts and diagrams. Check path structure and typography by hand and use another documented method for photographs or illustrations. Inspect the SVG contents before accepting a render. One independent quick-start run produced a blank preview, and its cause and applicability to other configurations remain unresolved. [Source 1](https://github.com/joanrod/star-vector/blob/main/README.md) [Source 2](https://starvector.github.io/) [Source 3](https://huggingface.co/starvector/starvector-1b-im2svg) [Source 4](https://huggingface.co/starvector/starvector-8b-im2svg) [Source 5](https://github.com/joanrod/star-vector/issues/68)

### Get the tool

- [Repository](https://github.com/joanrod/star-vector)
- [Documentation](https://github.com/joanrod/star-vector/blob/main/README.md)

## Wan2.1 first-and-last-frame video

Video, animation & film · Motion capture & character animation · Editing, captions & post-production · VFX, compositing & relighting

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a short transition using two reference frames to guide the beginning and end of a shot.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/Wan-Video/Wan2.1/blob/main/LICENSE.txt)
- **Creative results · documented:** The authors provide the FLF2V checkpoint, a documented single-GPU command path and sample scenes. The linked checkpoint covers the 14B 720p variant. [Source](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Apache-2.0 applies to the reviewed software. Review the FLF2V model card and the separate terms for reference media and optional services. The documented base route uses local computation and downloaded weights. Cloud GPU, optional prompt services and delivery assets can have separate costs. [Source](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)

Two anchors guide the shot. Inspect intermediate detail, object identity and temporal continuity, especially in fast motion or when the endpoints differ greatly. Source and documentation review.

### How it uses AI

The FLF2V inference route conditions the video diffusion model on the first frame, last frame and prompt to synthesize the intervening motion. [Source](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)

### Introduction

The FLF2V inference route conditions the video diffusion model on the first frame, last frame and prompt to synthesize the intervening motion. [Source 1](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source 2](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)

### What it is good for

Prototype a short transition using two reference frames to guide the beginning and end of a shot. [Source 1](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source 2](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)

### Demo & examples

The authors provide the FLF2V checkpoint, a documented single-GPU command path and sample scenes. The linked checkpoint covers the 14B 720p variant. [Source 1](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source 2](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source 2](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)

1. Use the official repository’s Python and GPU setup.
2. Select the 14B FLF2V checkpoint and prepare two authorized reference frames using the documented example.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source 2](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)

1. Pair the endpoint images with a concise motion description.
2. Generate a short test before investing in final frames. Compare endpoints, exposure, deformation and continuity at cuts.
3. Import the clip into the editor and retain the endpoint images and generation settings with the shot.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source 2](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)

- **Hardware:** The scoped path uses a CUDA GPU. The published 8.19 GB estimate is for the separate 1.3B text-to-video model. A general FLF2V VRAM minimum is not documented in the reviewed sources.
- **Software:** The official Wan2.1 inference environment and the FLF2V 14B 720p checkpoint. An editor is optional for generation and useful for review.
- **Platforms:** The official inference examples describe local single- and multi-GPU routes. The sources reviewed do not establish equivalent support for Metal or CPU-only inference.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Wan-Video/Wan2.1/blob/main/LICENSE.txt) [Source 2](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source 3](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)

- **Code:** Apache-2.0
- **Weights:** Apache-2.0 applies to the reviewed software. Review the FLF2V model card and the separate terms for reference media and optional services.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The documented base route uses local computation and downloaded weights. Cloud GPU, optional prompt services and delivery assets can have separate costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source 2](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)

### Limitations

Two anchors guide the shot. Inspect intermediate detail, object identity and temporal continuity, especially in fast motion or when the endpoints differ greatly. [Source 1](https://github.com/Wan-Video/Wan2.1/blob/main/README.md) [Source 2](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P)

### Get the tool

- [Repository](https://github.com/Wan-Video/Wan2.1)
- [Documentation](https://github.com/Wan-Video/Wan2.1/blob/main/README.md)

## SewingLDM

Fashion, textiles & wearable media · Fabric, garment and sewing-pattern generation · 3D, reconstruction & assets

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a digital garment pattern using a garment sketch or text and a target body shape.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/shengqiliu1/SewingLDM/blob/master/LICENSE)
- **Creative results · documented:** The authors’ ICCV publication shows the pattern generation task. The release includes an inference entry point and links the autoencoder and diffusion model checkpoints. [Source](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source](https://huggingface.co/liusq/sewingldm)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source](https://huggingface.co/liusq/sewingldm)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · verified:** An independent operator rendered a GarmentCodeData sample, extracted a sketch and ran pattern inference. They reported that the resulting design differed substantially from the reference. [Source](https://github.com/shengqiliu1/SewingLDM/issues/4)
- **Models, services and costs · documented:** Apache-2.0 applies to the reviewed repository software. The checkpoint, GarmentCodeData, upstream components and optional draping software need separate term checks. The documented path uses downloaded models and local compute. Resource costs depend on the selected hardware. No required hosted inference API appears in the documented example. [Source](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source](https://huggingface.co/liusq/sewingldm)

A predicted pattern is a starting point for digital garment work. Verify panel sizes, seam matching, material allowance and simulation before trusting fit or fabrication. Source and documentation review. The setup used to extract the garment sketch can matter. An independent reproduction using a sketch generated from a reference garment reported a substantial pattern mismatch.

### How it uses AI

The multimodal latent diffusion model generates structured sewing patterns from conditioning on text, body shape and garment sketches. A separate tool can drape the predicted JSON pattern. [Source](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source](https://huggingface.co/liusq/sewingldm)

### Introduction

The multimodal latent diffusion model generates structured sewing patterns from conditioning on text, body shape and garment sketches. A separate tool can drape the predicted JSON pattern. [Source 1](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source 2](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source 3](https://huggingface.co/liusq/sewingldm)

### What it is good for

Prototype a digital garment pattern using a garment sketch or text and a target body shape. [Source 1](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source 2](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source 3](https://huggingface.co/liusq/sewingldm)

### Demo & examples

The authors’ ICCV publication shows the pattern generation task. The release includes an inference entry point and links the autoencoder and diffusion model checkpoints. [Source 1](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source 2](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source 3](https://huggingface.co/liusq/sewingldm)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source 2](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source 3](https://huggingface.co/liusq/sewingldm)

1. Use the documented Python 3.10 and PyTorch 2.0.0 environment with the listed CUDA 11.8 wheel route.
2. Review both checkpoint files and the provided inference example. Set up GarmentCode separately if the result will be draped.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source 2](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source 3](https://huggingface.co/liusq/sewingldm)

1. Start with an example from the project, then change one authorized sketch, text or body reference.
2. Inspect the predicted JSON pattern panels and seam pairing.
3. For virtual garments, review the fit and drape in the documented GarmentCode workflow before revising the pattern.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source 2](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source 3](https://huggingface.co/liusq/sewingldm)

- **Hardware:** The documented build uses CUDA 11.8 packages. A minimum VRAM, RAM or storage figure was not found in the reviewed guidance.
- **Software:** The specified Python and PyTorch packages, the two released checkpoints, and GarmentCode for optional simulation. Training has separate data requirements.
- **Platforms:** The source supplies a local Python and CUDA setup and a shell example. Support for native Apple Metal, Windows and CPU-only inference was not established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/shengqiliu1/SewingLDM/blob/master/LICENSE) [Source 2](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source 3](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source 4](https://huggingface.co/liusq/sewingldm)

- **Code:** Apache-2.0
- **Weights:** Apache-2.0 applies to the reviewed repository software. The checkpoint, GarmentCodeData, upstream components and optional draping software need separate term checks.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The documented path uses downloaded models and local compute. Resource costs depend on the selected hardware. No required hosted inference API appears in the documented example.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source 2](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source 3](https://huggingface.co/liusq/sewingldm)

### Limitations

A predicted pattern is a starting point for digital garment work. Verify panel sizes, seam matching, material allowance and simulation before trusting fit or fabrication. The setup used to extract the garment sketch can matter. An independent reproduction using a sketch generated from a reference garment reported a substantial pattern mismatch. [Source 1](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md) [Source 2](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Multimodal_Latent_Diffusion_Model_for_Complex_Sewing_Pattern_Generation_ICCV_2025_paper.html) [Source 3](https://huggingface.co/liusq/sewingldm) [Source 4](https://github.com/shengqiliu1/SewingLDM/issues/4)

### Get the tool

- [Repository](https://github.com/shengqiliu1/SewingLDM)
- [Documentation](https://github.com/shengqiliu1/SewingLDM/blob/master/README.md)

## Additional open-source AI discoveries

Creative AI relevance and software license screened. Full installation, requirements and quality profiles are pending.

### Acoustic Projection Microphone System · MIT

Research a local translation bridge for an interactive exhibit with a spoken audio component.
The v11 source documents a Whisper transcription and NLLB translation path that can be combined with its microphone and audio routing controls.
Verify which hardware and local bridge configuration work together, inspect translation results for the proposed audience and identify the exact model license. Meta’s published distilled 600M NLLB variant is noncommercial.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Research a local translation bridge for an interactive exhibit with a spoken audio component.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/dfeen87/Acoustic-Projection-Microphone-System/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/dfeen87/Acoustic-Projection-Microphone-System/releases/tag/v11.0.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Verify which hardware and local bridge configuration work together, inspect translation results for the proposed audience and identify the exact model license. Meta’s published distilled 600M NLLB variant is noncommercial.

Verify which hardware and local bridge configuration work together, inspect translation results for the proposed audience and identify the exact model license. Meta’s published distilled 600M NLLB variant is noncommercial. Source and documentation review.

- [Official project README and documentation](https://github.com/dfeen87/Acoustic-Projection-Microphone-System/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/dfeen87/Acoustic-Projection-Microphone-System/blob/main/LICENSE)
- [Official v11 release scope](https://github.com/dfeen87/Acoustic-Projection-Microphone-System/blob/main/docs/releases/v11.0.0-bedrock.md)
- [Meta distilled NLLB model terms](https://huggingface.co/facebook/nllb-200-distilled-600M)
- [Official project release v11.0.0](https://github.com/dfeen87/Acoustic-Projection-Microphone-System/releases/tag/v11.0.0)
### flora-live · MIT

Study a camera-driven animated garden for a live visual installation.
The project publishes a webcam source that runs YOLO on incoming frames and marks detections. The README describes a live garden using that input.
The current flower-generation file is empty. Confirm how detections reach the browser scene, then review camera requirements, model terms and the proposed generation path.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Study a camera-driven animated garden for a live visual installation.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Keya-Datta/flora-live/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** The current flower-generation file is empty. Confirm how detections reach the browser scene, then review camera requirements, model terms and the proposed generation path.

The current flower-generation file is empty. Confirm how detections reach the browser scene, then review camera requirements, model terms and the proposed generation path. Source and documentation review.

- [Official project README and documentation](https://github.com/Keya-Datta/flora-live/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/Keya-Datta/flora-live/blob/main/LICENSE)
- [Official camera capture source](https://raw.githubusercontent.com/Keya-Datta/flora-live/main/backend/capture.py)
- [Current flower-generation file](https://raw.githubusercontent.com/Keya-Datta/flora-live/main/backend/generator/flower_generator.py)
### Inside Music YouTube Edition · Apache-2.0

Explore an immersive listening sketch using authorized separated stems placed around the viewer.
The project uses a documented model-based stem separation workflow and a WebVR scene for spatial playback of the output streams.
Review the separation dependencies, compatible browser/headset and media rights. The author describes the scene as an experiment.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Explore an immersive listening sketch using authorized separated stems placed around the viewer.

Evidence checked: 2026-11-30. No local execution implied.

Why Experimental: The project calls the current audiovisual experience an experiment and documents a separate dependency setup for separating and preparing its stems. https://github.com/isaccanedo/webvr-360-music/blob/master/README.md

- **Open-source software license · verified:** Read the entire Apache 2.0 grant, including copyright and patent permissions, redistribution, notices and warranty limits. The appended terms are the project’s standard grant application notice. Dependencies have separate terms. [Source](https://github.com/isaccanedo/webvr-360-music/blob/master/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review the separation dependencies, compatible browser/headset and media rights. The author describes the scene as an experiment.

Review the separation dependencies, compatible browser/headset and media rights. The author describes the scene as an experiment. Source and documentation review.

- [Official project README and documentation](https://github.com/isaccanedo/webvr-360-music/blob/master/README.md)
- [Reviewed software license declaration](https://github.com/isaccanedo/webvr-360-music/blob/master/LICENSE)
### Self Gradient Forcing · Apache-2.0

Compare temporal behavior of generated footage beyond a short-shot baseline.
The implementation uses self-gradient training and model inference for long-video extrapolation, with official model and prompt examples.
Review precise checkpoint and dataset terms, intended GPU configuration and long-versus-short inference limits.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Compare temporal behavior of generated footage beyond a short-shot baseline.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/zhuang2002/Self_Gradient_Forcing/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review precise checkpoint and dataset terms, intended GPU configuration and long-versus-short inference limits.

Review precise checkpoint and dataset terms, intended GPU configuration and long-versus-short inference limits. Source and documentation review.

- [Official project README and documentation](https://github.com/zhuang2002/Self_Gradient_Forcing/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/zhuang2002/Self_Gradient_Forcing/blob/main/LICENSE)
### Ergalics Studio · MIT

Develop a browser-based visual experiment with a controllable model-driven analysis step.
The scientific studio exposes procedural and model-backed operations, including a browser AI training plug-in and a configured agent assistant, alongside editable visual analysis.
Verify scoped model features, browser resource limits, dataset rights and which operations use an external provider.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Develop a browser-based visual experiment with a controllable model-driven analysis step.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/SnowLeopard-io/ErgalicsStudio/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Verify scoped model features, browser resource limits, dataset rights and which operations use an external provider.

Verify scoped model features, browser resource limits, dataset rights and which operations use an external provider. Source and documentation review.

- [Official project README and documentation](https://github.com/SnowLeopard-io/ErgalicsStudio/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/SnowLeopard-io/ErgalicsStudio/blob/main/LICENSE)
### LiveEdit · MIT

Review the model-assisted rough-cut and footage analysis route for a short edit proof.
The open front and backend use Gemini to analyze or generate video-related edit decisions and expose them through a local application workflow.
Check current provider and media terms, hosting and worker setup and which outcomes remain editable.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Review the model-assisted rough-cut and footage analysis route for a short edit proof.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/clencyc/LiveEdit/blob/master/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Check current provider and media terms, hosting and worker setup and which outcomes remain editable.

Check current provider and media terms, hosting and worker setup and which outcomes remain editable. Source and documentation review.

- [Official project README and documentation](https://github.com/clencyc/LiveEdit/blob/master/README.md)
- [Reviewed software license declaration](https://github.com/clencyc/LiveEdit/blob/master/LICENSE)
### Selects · MIT

Triage travel-photo bursts and export reviewed XMP ratings for an existing catalog.
The app documents local media indexing, model-based scoring and grouping, image search and sidecar export.
Check the current model route, runtime requirements and reliable import of the exported ratings.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Triage travel-photo bursts and export reviewed XMP ratings for an existing catalog.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/bihanikeshav/selects/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/bihanikeshav/selects/releases/tag/v0.1.21)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Check the current model route, runtime requirements and reliable import of the exported ratings.

Check the current model route, runtime requirements and reliable import of the exported ratings. Source and documentation review.

- [Official project README and documentation](https://github.com/bihanikeshav/selects/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/bihanikeshav/selects/blob/main/LICENSE)
- [Official project release v0.1.21](https://github.com/bihanikeshav/selects/releases/tag/v0.1.21)
### Acumen · MIT

Explore a narrative photo selection and review suggested ordering and XMP metadata.
The single-document app uses model judgment along with duplicate grouping and exports a sequence with sidecar evidence.
Verify whether the chosen model is local or hosted and review data, cost and evaluation scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Explore a narrative photo selection and review suggested ordering and XMP metadata.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/haiderf/acumen/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/haiderf/acumen/releases/tag/v3.2)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Verify whether the chosen model is local or hosted and review data, cost and evaluation scope.

Verify whether the chosen model is local or hosted and review data, cost and evaluation scope. Source and documentation review.

- [Official project README and documentation](https://github.com/haiderf/acumen/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/haiderf/acumen/blob/main/LICENSE)
- [Official project release v3.2](https://github.com/haiderf/acumen/releases/tag/v3.2)
### cull-audit · MIT

Compare the stability of AI culling decisions using a repeatable set of reviewed photographic inputs.
The software audits already generated model judgments and supports paired comparisons and costing evidence for photo selection.
Distinguish the keyless demonstration from real model results. Verify model provenance, rights and the definition of stability for the selected rubric.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Compare the stability of AI culling decisions using a repeatable set of reviewed photographic inputs.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/rmax-ai/cull-audit/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/rmax-ai/cull-audit/releases/tag/v0.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Distinguish the keyless demonstration from real model results. Verify model provenance, rights and the definition of stability for the selected rubric.

Distinguish the keyless demonstration from real model results. Verify model provenance, rights and the definition of stability for the selected rubric. Source and documentation review.

- [Official project README and documentation](https://github.com/rmax-ai/cull-audit/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/rmax-ai/cull-audit/blob/main/LICENSE)
- [Official project release v0.1.0](https://github.com/rmax-ai/cull-audit/releases/tag/v0.1.0)
### mvplus-subtitle · MIT

Review a draft Chinese subtitle track from a permitted local or opted-in cloud library workflow.
The project documents a local ASR and forced-alignment pipeline with separate LLM translation and output verification.
Review cloud-drive permissions, the GPU and driver combination, model and translation costs, and the explicit output location.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Review a draft Chinese subtitle track from a permitted local or opted-in cloud library workflow.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Singapo/mvplus-subtitle/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Singapo/mvplus-subtitle/releases/tag/v0.1.8)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review cloud-drive permissions, the GPU and driver combination, model and translation costs, and the explicit output location.

Review cloud-drive permissions, the GPU and driver combination, model and translation costs, and the explicit output location. Source and documentation review.

- [Official project README and documentation](https://github.com/Singapo/mvplus-subtitle/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/Singapo/mvplus-subtitle/blob/main/LICENSE)
- [Official project release v0.1.8](https://github.com/Singapo/mvplus-subtitle/releases/tag/v0.1.8)
### Reflection and Shadow Removal · MIT

Compare reflection cleanup on a duplicate still image and inspect recovered subject details.
The code and project documentation describe combining conventional preprocessing with a Pix2Pix-style learned stage for removing reflected or shadow regions.
Check training and checkpoint availability, platform requirements and actual output consistency.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Compare reflection cleanup on a duplicate still image and inspect recovered subject details.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/AryakBhattacharya/Reflection-and-Shadow-Removal/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Check training and checkpoint availability, platform requirements and actual output consistency.

Check training and checkpoint availability, platform requirements and actual output consistency. Source and documentation review.

- [Official project README and documentation](https://github.com/AryakBhattacharya/Reflection-and-Shadow-Removal/blob/main/Readme.md)
- [Reviewed software license declaration](https://github.com/AryakBhattacharya/Reflection-and-Shadow-Removal/blob/main/LICENSE)
### reflection-removal · MIT

Study single-image reflection suppression on a scanned or photographed reference.
The source describes distillation and model inference for reflection removal from one image, with comparative examples.
Verify the selected DINO or distilled checkpoint terms and full reproducibility for the desired platform.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Study single-image reflection suppression on a scanned or photographed reference.

Evidence checked: 2026-11-30. No local execution implied.

Why Experimental: The author identifies the reflection-removal model as work in progress and documents ongoing variant and distillation work. https://github.com/PINTO0309/reflection-removal/blob/main/README.md

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/PINTO0309/reflection-removal/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/PINTO0309/reflection-removal/releases/tag/onnx)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Verify the selected DINO or distilled checkpoint terms and full reproducibility for the desired platform.

Verify the selected DINO or distilled checkpoint terms and full reproducibility for the desired platform. Source and documentation review.

- [Official project README and documentation](https://github.com/PINTO0309/reflection-removal/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/PINTO0309/reflection-removal/blob/main/LICENSE)
- [Official project release onnx](https://github.com/PINTO0309/reflection-removal/releases/tag/onnx)
### XR-SpaceForge Pro · MIT

Review an inferred room layout with editable semantic objects for an XR scene proof.
The documentation describes scene reconstruction from visual inputs with a semantic layer for identifying and manipulating room objects.
Verify implemented and proposed functionality, exact capture/weights and end-to-end export to a supported viewer.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Review an inferred room layout with editable semantic objects for an XR scene proof.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/yeongwonshin/xr-space-forge-system/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Verify implemented and proposed functionality, exact capture/weights and end-to-end export to a supported viewer.

Verify implemented and proposed functionality, exact capture/weights and end-to-end export to a supported viewer. Source and documentation review.

- [Official project README and documentation](https://github.com/yeongwonshin/xr-space-forge-system/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/yeongwonshin/xr-space-forge-system/blob/main/LICENSE)
### Neural Latent Motion Retargeting · MIT

Study preserving a performed gesture when mapping movement to another rig.
The research code documents learned motion-sequence retargeting and a separate latent prediction stage. Its authored scope uses a robot motion representation useful as a technical rigging reference.
Check supported source and target skeletons, weight and data terms, and suitability for animation interchange.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Study preserving a performed gesture when mapping movement to another rig.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Tiantiansayhi/Robust-Real-time-Motion-Retargeting-via-Neural-Latent-Prediction/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Check supported source and target skeletons, weight and data terms, and suitability for animation interchange.

Check supported source and target skeletons, weight and data terms, and suitability for animation interchange. Source and documentation review.

- [Official project README and documentation](https://github.com/Tiantiansayhi/Robust-Real-time-Motion-Retargeting-via-Neural-Latent-Prediction/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/Tiantiansayhi/Robust-Real-time-Motion-Retargeting-via-Neural-Latent-Prediction/blob/main/LICENSE)
### Home-Gennie · MIT

Convert a generated interior design reference into a draft GLB for browser or XR layout review.
The source combines image generation and a depth-backprojection reconstruction route, with backend code for staging a new room mesh.
Check actual provider credentials, storage, mesh geometry requirements and browser/headset support.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Convert a generated interior design reference into a draft GLB for browser or XR layout review.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Akhassan12/Home-Gennie/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Check actual provider credentials, storage, mesh geometry requirements and browser/headset support.

Check actual provider credentials, storage, mesh geometry requirements and browser/headset support. Source and documentation review.

- [Official project README and documentation](https://github.com/Akhassan12/Home-Gennie/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/Akhassan12/Home-Gennie/blob/main/LICENSE)
### SVG ORA Studio · MIT

Generate a small editable SVG illustration using a selected hosted model and inspect the paths in the browser editor.
The React and TypeScript project connects Gemini or OpenRouter model generation to a browser SVG editing interface.
Confirm the selected API terms, costs, actual SVG interchange and provider-key handling before relying on it.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Generate a small editable SVG illustration using a selected hosted model and inspect the paths in the browser editor.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/seeb4coding/SVG-ORA-Studio/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/seeb4coding/SVG-ORA-Studio/releases/tag/SVG-ORA-Studio)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Confirm the selected API terms, costs, actual SVG interchange and provider-key handling before relying on it.

Confirm the selected API terms, costs, actual SVG interchange and provider-key handling before relying on it. Source and documentation review.

- [Official project README and documentation](https://github.com/seeb4coding/SVG-ORA-Studio/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/seeb4coding/SVG-ORA-Studio/blob/main/LICENSE)
- [Official project release SVG-ORA-Studio](https://github.com/seeb4coding/SVG-ORA-Studio/releases/tag/SVG-ORA-Studio)
### Spartrellis Studio · MIT

Test an image-to-GLB prop blocking workflow on the documented Windows local route.
The project coordinates TRELLIS inference and asset refinement, texture painting, rig fitting and GLB export through local workers and a browser interface.
Confirm the distribution and weight terms, and check device suitability for the specific CUDA or Vulkan route. The current note identifies optional experimental multi-view paths.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Test an image-to-GLB prop blocking workflow on the documented Windows local route.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Spartinus007/spartrellis-studio/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Spartinus007/spartrellis-studio/releases/tag/vulkan-multiview-20261128)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Confirm the distribution and weight terms, and check device suitability for the specific CUDA or Vulkan route. The current note identifies optional experimental multi-view paths.

Confirm the distribution and weight terms, and check device suitability for the specific CUDA or Vulkan route. The current note identifies optional experimental multi-view paths. Source and documentation review.

- [Official project README and documentation](https://github.com/Spartinus007/spartrellis-studio/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/Spartinus007/spartrellis-studio/blob/main/LICENSE)
- [Official project release vulkan-multiview-20261128](https://github.com/Spartinus007/spartrellis-studio/releases/tag/vulkan-multiview-20261128)
### Brick Flow Agent · MIT

Explore an editable brick assembly from a licensed reference image or written model brief.
The web editor uses an optional OpenAI-compatible model to propose parts placements, alongside an LDraw-based editable workspace and structural checks.
Verify model terms and the rights to library assets. Assess physical feasibility and editability of a small generated assembly.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Explore an editable brick assembly from a licensed reference image or written model brief.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ninjarz/brick-flow-agent/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Verify model terms and the rights to library assets. Assess physical feasibility and editability of a small generated assembly.

Verify model terms and the rights to library assets. Assess physical feasibility and editability of a small generated assembly. Source and documentation review.

- [Official project README and documentation](https://github.com/ninjarz/brick-flow-agent/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/ninjarz/brick-flow-agent/blob/main/LICENSE)
### Living Frame · MIT

Turn a still illustration into a layered WebGL parallax scene with masks and a restrained camera movement.
The local pipeline uses Depth Anything V2 and rembg to infer depth and foreground masks, then maps the layers to a Three.js scene.
Review exact checkpoint variants and first-run setup, plus browser handoff and edge or depth errors. The source’s performance claim needs scoped verification.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Turn a still illustration into a layered WebGL parallax scene with masks and a restrained camera movement.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ifalfahri/living-frame/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review exact checkpoint variants and first-run setup, plus browser handoff and edge or depth errors. The source’s performance claim needs scoped verification.

Review exact checkpoint variants and first-run setup, plus browser handoff and edge or depth errors. The source’s performance claim needs scoped verification. Source and documentation review.

- [Official project README and documentation](https://github.com/ifalfahri/living-frame/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/ifalfahri/living-frame/blob/main/LICENSE)
### Aurora Tree Studio · MIT

Use camera hand gestures to direct a custom particle composition and capture a short WebM proof.
The project documents a hand-driven particle renderer and gesture filtering, with separate WebGPU and WebGL2 backends and media export.
Check the exact hand recognition dependency and model terms, then reproduce interaction and export on the intended device.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Use camera hand gestures to direct a custom particle composition and capture a short WebM proof.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/2766792840/christmas-tree-gesture/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/2766792840/christmas-tree-gesture/releases/tag/v2.2.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Check the exact hand recognition dependency and model terms, then reproduce interaction and export on the intended device.

Check the exact hand recognition dependency and model terms, then reproduce interaction and export on the intended device. Source and documentation review.

- [Official project README and documentation](https://github.com/2766792840/christmas-tree-gesture/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/2766792840/christmas-tree-gesture/blob/main/LICENSE)
- [Official project release v2.2.0](https://github.com/2766792840/christmas-tree-gesture/releases/tag/v2.2.0)
### AgentSCAD · MIT

Generate a dimensioned draft piece in OpenSCAD and review the generated features and geometry checks.
The project coordinates a model-powered design/repair loop with OpenSCAD source, geometry inspection and editable design examples.
Review the local and provider setup, supported solver operations and whether an inspected part can be exported reproducibly.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Generate a dimensioned draft piece in OpenSCAD and review the generated features and geometry checks.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Kevoyuan/AgentSCAD/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Kevoyuan/AgentSCAD/releases/tag/v0.6.0.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review the local and provider setup, supported solver operations and whether an inspected part can be exported reproducibly.

Review the local and provider setup, supported solver operations and whether an inspected part can be exported reproducibly. Source and documentation review.

- [Official project README and documentation](https://github.com/Kevoyuan/AgentSCAD/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/Kevoyuan/AgentSCAD/blob/main/LICENSE)
- [Official project release v0.6.0.0](https://github.com/Kevoyuan/AgentSCAD/releases/tag/v0.6.0.0)
### openswx · Apache-2.0

Collaboratively revise a parameterized shape with an AI assistant contributing edits to the same document.
The desktop CAD system connects an agent to editable CAD operations through its local MCP server, with separate shared document and presence features.
Confirm the active collaboration and model service requirements, platform distributions and how the feature tree survives edits.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Collaboratively revise a parameterized shape with an AI assistant contributing edits to the same document.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/DukeOfCheese/openswx/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/DukeOfCheese/openswx/releases/tag/v0.5.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Confirm the active collaboration and model service requirements, platform distributions and how the feature tree survives edits.

Confirm the active collaboration and model service requirements, platform distributions and how the feature tree survives edits. Source and documentation review.

- [Official project README and documentation](https://github.com/DukeOfCheese/openswx/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/DukeOfCheese/openswx/blob/main/LICENSE)
- [Official project release v0.5.0](https://github.com/DukeOfCheese/openswx/releases/tag/v0.5.0)
### PrintPal AI CAD for FreeCAD · LGPL-2.1-or-later

Evaluate typed part generation and subsequent editable dimension changes in a FreeCAD workbench.
The available add-on integrates generated STEP geometry and named parameters into the active FreeCAD project. The generation route uses separately governed PrintPal services.
Review service credits, data handling and current runtime. Check dimension fidelity and feature editability independently.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Evaluate typed part generation and subsequent editable dimension changes in a FreeCAD workbench.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the full LGPL 2.1 software terms, including the retained notices, relinking and distribution requirements and the warranty and liability language. The add-on specifies LGPL-2.1-or-later. Hosted CAD generation has separate terms. [Source](https://github.com/printpal-io/printpal-freecad/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review service credits, data handling and current runtime. Check dimension fidelity and feature editability independently.

Review service credits, data handling and current runtime. Check dimension fidelity and feature editability independently. Source and documentation review.

- [Official project README and documentation](https://github.com/printpal-io/printpal-freecad/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/printpal-io/printpal-freecad/blob/main/LICENSE)
### One-Click VidGen · AGPL-3.0

Turn a short teaching script into a storyboard and a reviewable video proof with dialogue and captions.
The published Chinese project combines language-model storyboard planning, optional speech synthesis, subtitle recognition and image/video stages in its FastAPI and Vue workspace.
Review distro components, source vs packaged routes, selected speech and image terms, and actual cue timing on a first project.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Turn a short teaching script into a storyboard and a reviewable video proof with dialogue and captions.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU grant and compared its operative terms, warranty, liability and standard application appendix to the retained reference. Separate weights, media, plug-ins and services may have their own terms. [Source](https://github.com/IFRIT-Zhou/One-Click-VidGen/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review distro components, source vs packaged routes, selected speech and image terms, and actual cue timing on a first project.

Review distro components, source vs packaged routes, selected speech and image terms, and actual cue timing on a first project. Source and documentation review.

- [Official project README and documentation](https://github.com/IFRIT-Zhou/One-Click-VidGen/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/IFRIT-Zhou/One-Click-VidGen/blob/main/LICENSE)
### Cinematic Motion Engine · MIT

Prepare a short kinetic typography or overlay sequence with agent-authored graphics and timeline choices.
The source includes agent templates and motion-graphics automation for model-driven scene drafting and programmatic rendering.
Check which motions and typography are reproducible, source/media rights, render requirements and the required host.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prepare a short kinetic typography or overlay sequence with agent-authored graphics and timeline choices.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/roedyrustam/cinematic-motion-engine/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/roedyrustam/cinematic-motion-engine/releases/tag/v2.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Check which motions and typography are reproducible, source/media rights, render requirements and the required host.

Check which motions and typography are reproducible, source/media rights, render requirements and the required host. Source and documentation review.

- [Official project README and documentation](https://github.com/roedyrustam/cinematic-motion-engine/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/roedyrustam/cinematic-motion-engine/blob/main/LICENSE)
- [Official project release v2.1.0](https://github.com/roedyrustam/cinematic-motion-engine/releases/tag/v2.1.0)
### AI-based monitoring of 3D printing · MIT

Study visual process checks while making a small printed prop or prototype.
The code includes model, training and inference modules that classify printer-camera observations for printing quality control.
Verify the availability and terms of training data, supported cameras and whether the scoped model detects defects in a new print workflow.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Study visual process checks while making a small printed prop or prototype.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Green-AI-Hub-Mittelstand/AI-based-monitoring-of-3D-printing/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Verify the availability and terms of training data, supported cameras and whether the scoped model detects defects in a new print workflow.

Verify the availability and terms of training data, supported cameras and whether the scoped model detects defects in a new print workflow. Source and documentation review.

- [Official project README and documentation](https://github.com/Green-AI-Hub-Mittelstand/AI-based-monitoring-of-3D-printing/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/Green-AI-Hub-Mittelstand/AI-based-monitoring-of-3D-printing/blob/main/LICENSE)
### Prometheus Avatar SDK · MIT

Drive an illustrated or 3D playable character from a selected language-model conversation.
The SDK implements avatar-expression and lip-sync controls with a documented optional real-time voice/model example.
Character licenses, marketplace purchases, browser runtime and third-party model behavior need scoped review.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Drive an illustrated or 3D playable character from a selected language-model conversation.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/myths-labs/prometheus-avatar/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/myths-labs/prometheus-avatar/releases/tag/core-v0.11.4)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Character licenses, marketplace purchases, browser runtime and third-party model behavior need scoped review.

Character licenses, marketplace purchases, browser runtime and third-party model behavior need scoped review. Source and documentation review.

- [Official project README and documentation](https://github.com/myths-labs/prometheus-avatar/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/myths-labs/prometheus-avatar/blob/main/LICENSE)
- [Official project release core-v0.11.4](https://github.com/myths-labs/prometheus-avatar/releases/tag/core-v0.11.4)
### Crucible · MIT

Inspect a model-directed 3D scene layout and hand-edit its interaction or rendering properties.
The source exposes an agent-driven 3D engine route for constructing and modifying scene state.
Review actual runtime requirements and determine which editable exports and assets are supported.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Inspect a model-directed 3D scene layout and hand-edit its interaction or rendering properties.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/codepawl/crucible/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/codepawl/crucible/releases/tag/vegetation-scans-1.0.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review actual runtime requirements and determine which editable exports and assets are supported.

Review actual runtime requirements and determine which editable exports and assets are supported. Source and documentation review.

- [Official project README and documentation](https://github.com/codepawl/crucible/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/codepawl/crucible/blob/main/LICENSE)
- [Official project release vegetation-scans-1.0.0](https://github.com/codepawl/crucible/releases/tag/vegetation-scans-1.0.0)
### React AI Avatar · Apache-2.0

Add an animated, speaking character element to a small web media interaction.
The React source maps model-driven dialogue or speech to avatar presentation controls in a browser.
Verify the model and speech integration, supported renders and rights for supplied examples.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Add an animated, speaking character element to a small web media interaction.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/aralde/react-ai-avatar/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/aralde/react-ai-avatar/releases/tag/v0.7.1)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Verify the model and speech integration, supported renders and rights for supplied examples.

Verify the model and speech integration, supported renders and rights for supplied examples. Source and documentation review.

- [Official project README and documentation](https://github.com/aralde/react-ai-avatar/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/aralde/react-ai-avatar/blob/main/LICENSE)
- [Official project release v0.7.1](https://github.com/aralde/react-ai-avatar/releases/tag/v0.7.1)
### Mono CAD · Apache-2.0

Inspect editable generated engineering or garment geometry with a constrained design brief.
The project describes generative CAD connected to an implementation for editable geometry and textile simulation.
Review exactly available model routes, geometric limitations, textile handling and runtime requirements.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Inspect editable generated engineering or garment geometry with a constrained design brief.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/jbrandonp/mono-cad/blob/master/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review exactly available model routes, geometric limitations, textile handling and runtime requirements.

Review exactly available model routes, geometric limitations, textile handling and runtime requirements. Source and documentation review.

- [Official project README and documentation](https://github.com/jbrandonp/mono-cad/blob/master/README.md)
- [Reviewed software license declaration](https://github.com/jbrandonp/mono-cad/blob/master/LICENSE)
### Open4D · MIT

Inspect several reconstructed dynamic frames and compare 3D geometry interchange routes.
The source describes research tools for learned and conventional reconstruction or coding backends for time-varying geometry, including mesh and splat sequences.
Review exact learned backend, dependencies and documented package release status before trying a production workflow.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Inspect several reconstructed dynamic frames and compare 3D geometry interchange routes.

Evidence checked: 2026-11-30. No local execution implied.

Why Experimental: The current README says the PyPI release is still being prepared and lists steps for clearing its release ledger. https://github.com/open4dfoundation/Open4D/blob/main/README.md

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/open4dfoundation/Open4D/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/open4dfoundation/Open4D/releases/tag/v0.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review exact learned backend, dependencies and documented package release status before trying a production workflow.

Review exact learned backend, dependencies and documented package release status before trying a production workflow. Source and documentation review.

- [Official project README and documentation](https://github.com/open4dfoundation/Open4D/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/open4dfoundation/Open4D/blob/main/LICENSE)
- [Official project release v0.1.0](https://github.com/open4dfoundation/Open4D/releases/tag/v0.1.0)
### SceneFun3D Toolkit · MIT

Check a model’s functional part segmentation before using the predictions to author interactions in a scanned 3D scene.
The toolkit evaluates learned functionality segmentation, affordance grounding and motion estimates using the documented SceneFun3D validation assets. Its evaluators take outputs from a separate model.
Review the complete data terms, the model’s prediction format and the local evaluation route before preparing a detailed guide.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Check a model’s functional part segmentation before using the predictions to author interactions in a scanned 3D scene.

Evidence checked: 2026-11-30. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/SceneFun3D/scenefun3d/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review the complete data terms, the model’s prediction format and the local evaluation route before preparing a detailed guide.

Review the complete data terms, the model’s prediction format and the local evaluation route before preparing a detailed guide. Source and documentation review.

- [Official project README and documentation](https://github.com/SceneFun3D/scenefun3d/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/SceneFun3D/scenefun3d/blob/main/LICENSE)
- [Author evaluation guidelines](https://scenefun3d.github.io/documentation/benchmarks/guidelines/)
- [Toolkit and dataset terms](https://scenefun3d.github.io/documentation/license/)

Source collection completed: 2026-11-30T14:51:52.504506+00:00
Search is a bounded sample. Stars and recent pushes are discovery signals, not verified quality or meaningful upgrades.
