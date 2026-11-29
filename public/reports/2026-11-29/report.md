# AI Media Scout — 2026-11-29

Today's research includes 93 full guides and 14 additional screened discoveries. The guides complete 31 earlier screened records. The selected workflows include film-scan restoration, local captioning, sprite cutouts, editable chart and scene authoring, immersive sound and garment-pattern studies. The metadata screening covered 129,303 retained candidate records, including 17,449 from the opening-day backlog, and the archived pages from this run. A supplemental revisit of 47 initially interrupted GitHub queries logged 47 successful, 0 partial and 0 failed follow-up responses. 99 distinct GitHub queries had bounded result sets after the follow-up. Repository queries, model tasks and primary-source supplements document the scope, source limits and coverage gaps. Unresolved quality checks remain visible on each entry.

Documentation reviewed today. Tools are not hands-on tested unless explicitly stated. Requirements and performance remain source-specific.

## Coverage

| Field | Finding |
| --- | --- |
| Images & design | The nobg package documents using learned alpha mattes and a separate foreground-color refinement step to reduce old-background halos in hair and motion blur. Model downloads and the package grant need separate review. [Source 1](https://pypi.org/project/nobg/) |
| Video, animation & film | DreamStereo’s authors describe using temporally consistent inpainting to fill occlusions in warped stereo video. The result is a research workflow for stereo-video finishing, with project-specific inference requirements. [Source 1](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_DreamStereo_Towards_Real-Time_Stereo_Inpainting_for_HD_Videos_CVPR_2026_paper.html) |
| Audio, music & voice | The audio-separator package documents choosing a separation model before exporting isolated audio streams for editing or remixing. Individual model availability and terms can differ across the supported architectures. [Source 1](https://pypi.org/project/audio-separator/) |
| 3D, reconstruction & assets | TRELLIS.2 documents image-conditioned 3D asset synthesis and texture-bearing surface representations. Previewable geometry still needs review before a mesh is treated as a production or fabrication asset. [Source 1](https://microsoft.github.io/TRELLIS.2/) |
| Browser tools & web media | Transformers.js documents running model inference in JavaScript, including browser execution with a supported WebGPU backend. That is a route for an in-browser media tool, with accelerator and model support checked individually. [Source 1](https://huggingface.co/docs/transformers.js/en/index) |
| WebXR, VR & AR | The MediaPipe browser guide documents camera-based hand landmark inference, an input path for gesture-driven XR prototypes. The documentation covers the web model. Headset support needs separate verification. [Source 1](https://developers.google.com/mediapipe/solutions/vision/hand_landmarker/web_js) |
| Computational art & creative coding | ml5.js offers learning materials for artists, students and creative coders using models in browser sketches. The source review treats graphics code, the selected model, and the library’s current grant separately. [Source 1](https://ml5js.org/) |
| Interactive, immersive & live media | The score documentation describes routing position and segmentation outputs from a vision model through a patch to OSC, geometry or light cues. It gives a concrete way to turn camera movement into stage or gallery interactivity. [Source 1](https://ossia.io/realtime-ai.html) |
| 3D printing & generative CAD | Text2CAD describes a transformer that generates a parametric modeling sequence from a written part description, a route to editable design studies. The paper does not establish the generated part’s manufacturing tolerances or print readiness. [Source 1](https://arxiv.org/abs/2409.17106) |
| Games & production pipelines | The GodotAI listing documents an editor integration that can use a local Ollama model to assist game work. The editor add-on, model weights and any selected network backend have separate terms. [Source 1](https://godotengine.org/asset-library/asset/4916) |
| Motion capture & character animation | MotionMaster describes a common framework for text-driven motion creation and editing using captured movement plus synthesized data. A downstream character’s skeleton and retargeting need their own checks. [Source 1](https://openaccess.thecvf.com/content/CVPR2026/html/Jiang_MotionMaster_Generalizable_Text-Driven_Motion_Generation_and_Editing_CVPR_2026_paper.html) |
| Avatars, digital humans & lip sync | The LivePortrait project demonstrates transferring motion to a reference portrait. Use the author demos to understand the controls, with identity rights, input limitations and dependent weights checked separately. [Source 1](https://liveportrait.github.io/) |
| VFX, compositing & relighting | Object-WIPER’s authors use a supplied object mask and video-model attention to remove an object and associated visual effects. Their paper provides context for a clean-plate study. A publisher example does not qualify as production validation. [Source 1](https://openaccess.thecvf.com/content/CVPR2026/html/Kushwaha_Object-WIPER_Training-Free_Object_and_Associated_Effect_Removal_in_Videos_CVPR_2026_paper.html) |
| Spatial audio & volumetric media | IEM’s Ambisonic plugins are a reference for monitoring and routing immersive stems. The searched neural upmix dataset was unavailable without access, so neural separation and integration with an Ambisonic mix remain separate evidence questions. [Source 1](https://plugins.iem.at/) [Source 2](https://huggingface.co/datasets/nick7ong/upmix-5.1-test-set) |
| Photogrammetry, scanning & neural rendering | MapAnything’s authors describe deriving a dense 3D scene from image and optional camera/depth inputs. The capture route can support a layout or reference scan. It does not establish a production asset or measurement tolerance. [Source 1](https://map-anything.github.io/) |
| Editing, captions & post-production | Kdenlive’s current manual shows how to generate editable subtitle tracks with a configured Whisper or VOSK engine. Its optional translation configuration has a separate model dependency. [Source 1](https://docs.kdenlive.org/en/effects_and_filters/speech_to_text.html) [Source 2](https://docs.kdenlive.org/en/getting_started/configure_kdenlive/configuration_plugins.html) |
| Vector graphics, illustration & textures | StarVector’s author page illustrates learned generation of SVG code from reference visuals. Editable vector output helps design iteration. Previewing it does not verify source-font or component terms. [Source 1](https://starvector.github.io/) |
| Typography, fonts & layout | VecGlypher uses a language model to output editable SVG paths for glyphs, conditioned on descriptions or reference examples. The paper’s experiments are distinct from verifying deployable code and font or training-data rights. [Source 1](https://arxiv.org/abs/2602.21461) |
| Storyboarding, narrative & comics | SillyTavern’s World Info documentation describes supplying model context from lore records. That supports continuity in narrative experiments. Model choice, factual consistency and any service charges need their own review. [Source 1](https://docs.sillytavern.app/usage/core-concepts/worldinfo/) |
| Creative publishing & presentation | Docling documents converting source documents into structured representations with layout and OCR components. This can support a searchable or editable publishing handoff. Complex pages still warrant inspection. [Source 1](https://docling-project.github.io/docling/) |
| Photography, restoration & color | OpenEnlarge’s project site and technical docs separate film inversion from learned dust correction and local neural upscaling. The optional cloud enhancement route changes the privacy and dependency picture. [Source 1](https://openenlarge.io/) [Source 2](https://openenlarge.io/docs/zh/tools/crop-dust) |
| Data art & scientific visualization | TensorBoard’s embedding projector documents navigating learned vectors and adding labels or thumbnails. This gives a concrete route for inspecting clustered creative assets. The underlying embedding model fixes what similarity means. [Source 1](https://www.tensorflow.org/tensorboard/tensorboard_projector_plugin) |
| Physical, robotic & kinetic installations | PREMIERE’s AI-Toolbox project materials describe using learned movement and generation tools for performance production. Its README was available, with the attempted license path returning 404 and software eligibility still unresolved. [Source 1](https://gitlab.com/ilsp-spmd-all/premiere_group/ai-toolbox/AIToolbox/-/raw/main/README.md) |
| Performance, projection & stage media | The LocalVocal author’s OBS listing documents Whisper-based captions for a live audio source. That can support access during performances. The selected language, model and processing delay still need event-specific testing. [Source 1](https://obsproject.com/forum/resources/localvocal-local-live-captions-translation-on-the-go.1769/) |
| Fashion, textiles & wearable media | SewFormer’s authors describe predicting sewing-pattern pieces and assembly from a garment image. The inferred reconstruction is a digitization aid. Dimensional fit and production-ready patterns still need garment-specific verification. [Source 1](https://sewformer.github.io/) |
| Accessible media & assistive creation | MAIDR documents adding model-assisted descriptions alongside keyboard, sonification, and braille routes for charts. Review the AI backend separately and retain human validation of descriptions for an accessible publication. [Source 1](https://maidr.ai/) |
| Mobile, edge & on-device creation | The Apple Core ML diffusion model card describes an on-device deployment artifact. Hardware, model rights and first-use support depend on the selected target and application, so the card is a deployment lead. [Source 1](https://huggingface.co/apple/coreml-stable-diffusion-2-1-base) |
| Creative learning & authoring | Machine Learning for Kids documents accessible training projects that can be connected to Scratch programs. A simple model-powered classroom interaction is a useful creative learning workflow, with the service and local use path separate. [Source 1](https://machinelearningforkids.co.uk/) |
| Archives, media restoration & collections | OCR-D’s project documents automated optical text recognition and workflows for digitized historical materials. Language models, layout segmentation, and a representative scan quality check matter before publishing a collection. [Source 1](https://ocr-d.de/en/) |
| Emerging & cross-disciplinary creative AI | Score’s project documents inserting ONNX model inference into the same patch as time-based media and sensors. Test the scoped model node’s platform and compute route individually. [Source 1](https://ossia.io/realtime-ai.html) |
| Neural film scan, color and reflection recovery | OpenEnlarge’s Chinese technical documentation describes a model download and a mask-based dust-removal stage that the editor can apply to a scan. Its film-base inversion is a separate signal-processing step. [Source 1](https://openenlarge.io/docs/zh/tools/crop-dust) [Source 2](https://openenlarge.io/) |
| Machine-assisted spatial sound and surround post | The searched UpmixAI test-set endpoint returned an access barrier and its referenced source repository was unavailable in the live repository check. IEM’s source documents the downstream playback reference. Complete neural upmix code and rights remain open. [Source 1](https://huggingface.co/datasets/nick7ong/upmix-5.1-test-set) [Source 2](https://plugins.iem.at/) |
| Vector glyph synthesis and scene-text editing | VecGlypher’s published approach predicts SVG path tokens instead of a raster intermediate. That makes the author examples relevant to a font designer evaluating a reference-to-outline workflow. The code and font rights need separate checks. [Source 1](https://arxiv.org/abs/2602.21461) |
| Semantic scene graphs and reusable 3D objects | SceneFun3D documents benchmark annotations for finding functional parts of captured environments, while OpenFunGraph describes predicting objects and functional relations in posed RGB-D scenes. The benchmark and a usable scene-authoring tool are separate. [Source 1](https://openfungraph.github.io/) [Source 2](https://scenefun3d.github.io/index.html) |
| Model-assisted rotoscoping and character animation | One-to-All Animation’s paper describes guiding an illustrated character with pose motion even when the reference proportions and motion source differ. Compare pose transfer and visual consistency across your own character references before relying on it. [Source 1](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html) |
| Accessible live captions and signed media | LocalVocal’s OBS author page shows an audio-filter workflow with local Whisper recognition for captions and translation. Live captions require checking venue audio, language coverage and latency. Signed-media reconstruction remains a separate task. [Source 1](https://obsproject.com/forum/resources/localvocal-local-live-captions-translation-on-the-go.1769/) |
| Node-based motion graphics and procedural handoffs | Score’s first-party guide connects learned pose estimates to geometric objects within a patch, offering a cited model-to-graphics handoff. Blender Projects was also searched for model-driven node tools, with its direct archive returning an access error. [Source 1](https://ossia.io/realtime-ai.html) [Source 2](https://projects.blender.org/lab/blender_mcp) |
| Fabric, garment and sewing-pattern generation | SewFormer illustrates how image-conditioned inference can generate virtual pattern pieces and their connections. Review measurements, fabric assumptions and ease before interpreting that virtual output as a fitted sewing pattern. [Source 1](https://sewformer.github.io/) |

## Search and review counts

38 creative fields; 247/247 repository queries attempted; 19/19 model-task queries attempted. 19601 distinct source candidates and 927 model leads. 93 detailed profiles and 14 additional screened discoveries. Source gaps: 46 failed repository queries, 1 partial repository queries, 92 bounded repository queries, 0 failed model-task queries and 2 web ecosystem gaps. Raw search candidates include duplicates of known tools, excluded projects and projects awaiting review; they are not verified recommendations.

## Research beyond GitHub

- **gitlab** · searched: Searched creative and local-first projects and inspected the PREMIERE AI-Toolbox’s overview and raw README. This performance tool is a primary lead. The attempted full-license retrieval did not establish eligibility. [Source](https://gitlab.com/ilsp-spmd-all/premiere_group/ai-toolbox/AIToolbox/-/raw/main/README.md) [Source](https://gitlab.com/explore/projects/topics/local-first)
- **codeberg** · gap: Searched for Whisper captioning, diffusion and media-editing code on the host. The live search returned a robots access block. No current license or candidate conclusion follows from that gap.
- **sourcehut** · gap: Searched the source host for OCR, Whisper transcription and generative creative tools. The live search reported a robots access block and no qualifying source was established.
- **packages** · searched: Read PyPI publisher metadata for nobg and audio-separator. Their model-based imaging and sound workflows have documented API routes. Dependencies, weight terms and packages were scoped individually. [Source](https://pypi.org/project/nobg/) [Source](https://pypi.org/project/audio-separator/)
- **creative-plugins** · searched: Checked the OBS host listing for local live captioning, and the Godot asset listing for an editor model integration. Also checked the nobg ComfyUI registry entry against its separate package. [Source](https://obsproject.com/forum/resources/localvocal-local-live-captions-translation-on-the-go.1769/) [Source](https://godotengine.org/asset-library/asset/4916) [Source](https://registry.comfy.org/nodes/nobg)
- **project-sites** · searched: Reviewed OpenEnlarge’s film restoration workflow and ossia score’s examples of local model inference in an audiovisual patch. Host, model and platform dependencies differ by route. [Source](https://openenlarge.io/) [Source](https://ossia.io/realtime-ai.html)
- **research-code** · searched: Reviewed authors’ creative workflows for 3D track-based video editing, dynamic-object removal, and image-driven character animation. A paper and results were treated as leads until source and complete code terms could be checked. [Source](https://edit-by-track.github.io/) [Source](https://openaccess.thecvf.com/content/CVPR2026/html/Kushwaha_Object-WIPER_Training-Free_Object_and_Associated_Effect_Removal_in_Videos_CVPR_2026_paper.html) [Source](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)
- **international** · searched: Read the Chinese OpenEnlarge dust-correction and AI tooling docs and Japanese OpenCaptions editor docs. The results included local cleanup and captioning paths with separate model and export terms. [Source](https://openenlarge.io/docs/zh/tools/crop-dust) [Source](https://openenlarge.io/docs/zh/tools/ai) [Source](https://opencaptions.app/ja/)

## Collection limitations

- images: bounded or incomplete query: topic:diffusion pushed:>=2026-10-30 is:public fork:false archived:false (200 of 258 matches sampled)
- images: bounded or incomplete query: topic:diffusion is:public fork:false archived:false (200 of 1576 matches sampled)
- images: bounded or incomplete query: AI image generation pushed:>=2026-10-30 is:public fork:false archived:false (400 of 1693 matches sampled)
- images: bounded or incomplete query: AI image generation created:>=2026-10-30 is:public fork:false archived:false (200 of 800 matches sampled)
- images: bounded or incomplete query: AI image generation is:public fork:false archived:false (300 of 16714 matches sampled)
- video: bounded or incomplete query: AI video pushed:>=2026-10-30 is:public fork:false archived:false (200 of 18378 matches sampled)
- video: bounded or incomplete query: AI video created:>=2026-10-30 is:public fork:false archived:false (300 of 12397 matches sampled)
- video: bounded or incomplete query: AI video is:public fork:false archived:false (200 of 103108 matches sampled)
- video: bounded or incomplete query: topic:video-generation pushed:>=2026-10-30 is:public fork:false archived:false (200 of 2390 matches sampled)
- video: bounded or incomplete query: topic:video-generation created:>=2026-10-30 is:public fork:false archived:false (200 of 1064 matches sampled)
- video: bounded or incomplete query: topic:video-generation is:public fork:false archived:false (200 of 5981 matches sampled)
- audio: bounded or incomplete query: topic:music-generation pushed:>=2026-10-30 is:public fork:false archived:false (300 of 407 matches sampled)
- audio: bounded or incomplete query: topic:music-generation is:public fork:false archived:false (200 of 1521 matches sampled)
- audio: bounded or incomplete query: AI audio pushed:>=2026-10-30 is:public fork:false archived:false (200 of 4497 matches sampled)
- audio: bounded or incomplete query: AI audio created:>=2026-10-30 is:public fork:false archived:false (200 of 2407 matches sampled)
- audio: bounded or incomplete query: AI audio is:public fork:false archived:false (200 of 31791 matches sampled)
- 3d: bounded or incomplete query: 3D generation pushed:>=2026-10-30 is:public fork:false archived:false (200 of 701 matches sampled)
- 3d: bounded or incomplete query: 3D generation created:>=2026-10-30 is:public fork:false archived:false (200 of 370 matches sampled)
- 3d: bounded or incomplete query: 3D generation is:public fork:false archived:false (200 of 6375 matches sampled)
- 3d: bounded or incomplete query: topic:3d-reconstruction pushed:>=2026-10-30 is:public fork:false archived:false (200 of 343 matches sampled)
- 3d: bounded or incomplete query: topic:3d-reconstruction is:public fork:false archived:false (200 of 2244 matches sampled)
- web: bounded or incomplete query: topic:webgpu pushed:>=2026-10-30 is:public fork:false archived:false (200 of 1561 matches sampled)
- web: bounded or incomplete query: topic:webgpu created:>=2026-10-30 is:public fork:false archived:false (200 of 557 matches sampled)
- web: bounded or incomplete query: topic:webgpu is:public fork:false archived:false (200 of 4151 matches sampled)
- xr: bounded or incomplete query: AI WebXR is:public fork:false archived:false (199 of 217 matches sampled)
- xr: bounded or incomplete query: AI VR pushed:>=2026-10-30 is:public fork:false archived:false (200 of 436 matches sampled)
- xr: bounded or incomplete query: AI VR created:>=2026-10-30 is:public fork:false archived:false (200 of 243 matches sampled)
- xr: bounded or incomplete query: AI VR is:public fork:false archived:false (200 of 3250 matches sampled)
- computational: bounded or incomplete query: AI creative coding is:public fork:false archived:false (200 of 1076 matches sampled)
- computational: bounded or incomplete query: topic:generative-art pushed:>=2026-10-30 is:public fork:false archived:false (200 of 1334 matches sampled)
- computational: bounded or incomplete query: topic:generative-art created:>=2026-10-30 is:public fork:false archived:false (200 of 679 matches sampled)
- computational: bounded or incomplete query: topic:generative-art is:public fork:false archived:false (200 of 5135 matches sampled)
- interactive: bounded or incomplete query: AI interactive art is:public fork:false archived:false (200 of 749 matches sampled)
- fabrication: bounded or incomplete query: AI CAD pushed:>=2026-10-30 is:public fork:false archived:false (200 of 995 matches sampled)
- fabrication: bounded or incomplete query: AI CAD created:>=2026-10-30 is:public fork:false archived:false (200 of 503 matches sampled)
- fabrication: bounded or incomplete query: AI CAD is:public fork:false archived:false (200 of 3985 matches sampled)
- fabrication: bounded or incomplete query: AI 3D printing is:public fork:false archived:false (200 of 421 matches sampled)
- gaming: bounded or incomplete query: AI game assets pushed:>=2026-10-30 is:public fork:false archived:false (200 of 218 matches sampled)
- gaming: bounded or incomplete query: AI game assets is:public fork:false archived:false (200 of 842 matches sampled)
- gaming: bounded or incomplete query: AI blender pushed:>=2026-10-30 is:public fork:false archived:false (200 of 777 matches sampled)
- gaming: bounded or incomplete query: AI blender created:>=2026-10-30 is:public fork:false archived:false (200 of 534 matches sampled)
- gaming: bounded or incomplete query: AI blender is:public fork:false archived:false (200 of 2380 matches sampled)
- motion: bounded or incomplete query: AI motion capture is:public fork:false archived:false (200 of 271 matches sampled)
- motion: bounded or incomplete query: motion generation pushed:>=2026-10-30 is:public fork:false archived:false (200 of 220 matches sampled)
- motion: bounded or incomplete query: motion generation is:public fork:false archived:false (200 of 1699 matches sampled)
- avatars: bounded or incomplete query: AI avatar pushed:>=2026-10-30 is:public fork:false archived:false (200 of 846 matches sampled)
- avatars: bounded or incomplete query: AI avatar created:>=2026-10-30 is:public fork:false archived:false (200 of 452 matches sampled)
- avatars: bounded or incomplete query: AI avatar is:public fork:false archived:false (200 of 6646 matches sampled)
- avatars: bounded or incomplete query: lip sync pushed:>=2026-10-30 is:public fork:false archived:false (200 of 461 matches sampled)
- avatars: bounded or incomplete query: lip sync created:>=2026-10-30 is:public fork:false archived:false (200 of 297 matches sampled)
- avatars: bounded or incomplete query: lip sync is:public fork:false archived:false (200 of 2873 matches sampled)
- vfx: bounded or incomplete query: AI visual effects is:public fork:false archived:false (200 of 471 matches sampled)
- capture: bounded or incomplete query: topic:gaussian-splatting pushed:>=2026-10-30 is:public fork:false archived:false (200 of 366 matches sampled)
- capture: bounded or incomplete query: topic:gaussian-splatting is:public fork:false archived:false (400 of 1251 matches sampled)
- capture: HTTP 502 from api.github.com/search/repositories; source not collected
- capture: bounded or incomplete query: neural reconstruction is:public fork:false archived:false (100 of 1401 matches sampled)
- editing: bounded or incomplete query: AI video editing pushed:>=2026-10-30 is:public fork:false archived:false (200 of 1470 matches sampled)
- editing: bounded or incomplete query: AI video editing created:>=2026-10-30 is:public fork:false archived:false (200 of 1001 matches sampled)
- editing: bounded or incomplete query: AI video editing is:public fork:false archived:false (200 of 4987 matches sampled)
- editing: bounded or incomplete query: AI subtitle pushed:>=2026-10-30 is:public fork:false archived:false (200 of 516 matches sampled)
- editing: bounded or incomplete query: AI subtitle created:>=2026-10-30 is:public fork:false archived:false (200 of 277 matches sampled)
- editing: bounded or incomplete query: AI subtitle is:public fork:false archived:false (200 of 2644 matches sampled)
- vector: bounded or incomplete query: AI SVG pushed:>=2026-10-30 is:public fork:false archived:false (200 of 808 matches sampled)
- vector: bounded or incomplete query: AI SVG created:>=2026-10-30 is:public fork:false archived:false (200 of 491 matches sampled)
- vector: bounded or incomplete query: AI SVG is:public fork:false archived:false (200 of 2569 matches sampled)
- typography: bounded or incomplete query: AI typography pushed:>=2026-10-30 is:public fork:false archived:false (200 of 229 matches sampled)
- typography: bounded or incomplete query: AI typography is:public fork:false archived:false (200 of 887 matches sampled)
- typography: bounded or incomplete query: font generation is:public fork:false archived:false (200 of 436 matches sampled)
- storytelling: bounded or incomplete query: AI storyboard pushed:>=2026-10-30 is:public fork:false archived:false (200 of 588 matches sampled)
- storytelling: bounded or incomplete query: AI storyboard created:>=2026-10-30 is:public fork:false archived:false (200 of 364 matches sampled)
- storytelling: bounded or incomplete query: AI storyboard is:public fork:false archived:false (200 of 2326 matches sampled)
- storytelling: bounded or incomplete query: AI comic pushed:>=2026-10-30 is:public fork:false archived:false (200 of 298 matches sampled)
- storytelling: bounded or incomplete query: AI comic is:public fork:false archived:false (200 of 3348 matches sampled)
- publishing: bounded or incomplete query: AI presentation pushed:>=2026-10-30 is:public fork:false archived:false (200 of 1166 matches sampled)
- publishing: bounded or incomplete query: AI presentation created:>=2026-10-30 is:public fork:false archived:false (200 of 695 matches sampled)
- publishing: bounded or incomplete query: AI presentation is:public fork:false archived:false (200 of 9592 matches sampled)
- publishing: bounded or incomplete query: AI publishing pushed:>=2026-10-30 is:public fork:false archived:false (200 of 1038 matches sampled)
- publishing: bounded or incomplete query: AI publishing created:>=2026-10-30 is:public fork:false archived:false (200 of 489 matches sampled)
- publishing: bounded or incomplete query: AI publishing is:public fork:false archived:false (200 of 4833 matches sampled)
- photography: bounded or incomplete query: AI photo restoration is:public fork:false archived:false (200 of 231 matches sampled)
- photography: bounded or incomplete query: AI colorization pushed:>=2026-10-30 is:public fork:false archived:false (200 of 516 matches sampled)
- photography: bounded or incomplete query: AI colorization created:>=2026-10-30 is:public fork:false archived:false (200 of 317 matches sampled)
- photography: bounded or incomplete query: AI colorization is:public fork:false archived:false (200 of 5239 matches sampled)
- visualization: bounded or incomplete query: AI visualization pushed:>=2026-10-30 is:public fork:false archived:false (200 of 3010 matches sampled)
- visualization: bounded or incomplete query: AI visualization created:>=2026-10-30 is:public fork:false archived:false (200 of 1701 matches sampled)
- visualization: bounded or incomplete query: AI visualization is:public fork:false archived:false (200 of 40765 matches sampled)
- visualization: bounded or incomplete query: AI data art is:public fork:false archived:false (200 of 1086 matches sampled)
- performance: bounded or incomplete query: AI live visuals is:public fork:false archived:false (200 of 868 matches sampled)
- fashion: bounded or incomplete query: AI fashion design is:public fork:false archived:false (200 of 689 matches sampled)
- fashion: bounded or incomplete query: AI textile is:public fork:false archived:false (200 of 566 matches sampled)
- accessibility: bounded or incomplete query: AI audio description is:public fork:false archived:false (200 of 287 matches sampled)
- mobile: Could not read api.github.com/search/repositories: URLError
- education: Could not read api.github.com/search/repositories: URLError
- education: Could not read api.github.com/search/repositories: URLError
- education: Could not read api.github.com/search/repositories: URLError
- education: Could not read api.github.com/search/repositories: URLError
- education: Could not read api.github.com/search/repositories: URLError
- education: Could not read api.github.com/search/repositories: URLError
- preservation: Could not read api.github.com/search/repositories: URLError
- preservation: Could not read api.github.com/search/repositories: URLError
- preservation: Could not read api.github.com/search/repositories: URLError
- preservation: Could not read api.github.com/search/repositories: URLError
- preservation: Could not read api.github.com/search/repositories: URLError
- preservation: Could not read api.github.com/search/repositories: URLError
- frontier: Could not read api.github.com/search/repositories: URLError
- frontier: Could not read api.github.com/search/repositories: URLError
- frontier: bounded or incomplete query: AI creative tools is:public fork:false archived:false (200 of 2226 matches sampled)
- frontier: Could not read api.github.com/search/repositories: TimeoutError
- frontier: Could not read api.github.com/search/repositories: TimeoutError
- frontier: Could not read api.github.com/search/repositories: TimeoutError
- frontier: Could not read api.github.com/search/repositories: TimeoutError
- frontier: bounded or incomplete query: AI new media is:public fork:false archived:false (200 of 541 matches sampled)
- vector-glyph-synthesis: Could not read api.github.com/search/repositories: URLError
- semantic-scene-authoring: Could not read api.github.com/search/repositories: URLError
- semantic-scene-authoring: Could not read api.github.com/search/repositories: URLError
- semantic-scene-authoring: Could not read api.github.com/search/repositories: URLError
- semantic-scene-authoring: Could not read api.github.com/search/repositories: URLError
- semantic-scene-authoring: Could not read api.github.com/search/repositories: URLError
- semantic-scene-authoring: Could not read api.github.com/search/repositories: URLError
- capture-to-animation: Could not read api.github.com/search/repositories: URLError
- capture-to-animation: Could not read api.github.com/search/repositories: URLError
- capture-to-animation: Could not read api.github.com/search/repositories: URLError
- capture-to-animation: Could not read api.github.com/search/repositories: URLError
- capture-to-animation: Could not read api.github.com/search/repositories: URLError
- capture-to-animation: Could not read api.github.com/search/repositories: URLError
- live-accessible-captions: Could not read api.github.com/search/repositories: URLError
- live-accessible-captions: Could not read api.github.com/search/repositories: URLError
- live-accessible-captions: Could not read api.github.com/search/repositories: URLError
- live-accessible-captions: Could not read api.github.com/search/repositories: URLError
- live-accessible-captions: Could not read api.github.com/search/repositories: URLError
- live-accessible-captions: Could not read api.github.com/search/repositories: URLError
- node-graphics-production: Could not read api.github.com/search/repositories: URLError
- node-graphics-production: Could not read api.github.com/search/repositories: URLError
- node-graphics-production: Could not read api.github.com/search/repositories: URLError
- node-graphics-production: Could not read api.github.com/search/repositories: URLError
- node-graphics-production: Could not read api.github.com/search/repositories: URLError
- node-graphics-production: Could not read api.github.com/search/repositories: URLError
- fabric-pattern-workflows: Could not read api.github.com/search/repositories: URLError
- fabric-pattern-workflows: Could not read api.github.com/search/repositories: URLError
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
- Watchlist nordup/askaboard: HTTP 404 from api.github.com/repos/nordup/askaboard; source not collected (earlier attempt in this observation)
- Watchlist tju-tomorrow/lingrui-cavanote: HTTP 404 from api.github.com/repos/tju-tomorrow/lingrui-cavanote; source not collected (earlier attempt in this observation)
- Watchlist hitkeeen/blender-ai-addon: HTTP 404 from api.github.com/repos/hitkeeen/blender-ai-addon; source not collected (earlier attempt in this observation)
- Watchlist devjay4561/flowpaper: HTTP 404 from api.github.com/repos/devjay4561/flowpaper; source not collected
- Watchlist namiduharshana/minutecanvas: HTTP 404 from api.github.com/repos/namiduharshana/minutecanvas; source not collected (earlier attempt in this observation)
- Watchlist noah-hardy/gesture: HTTP 502 from api.github.com/repos/noah-hardy/gesture; source not collected
- Watchlist calemediadev/cale-ai-workbench: HTTP 404 from api.github.com/repos/calemediadev/cale-ai-workbench; source not collected (earlier attempt in this observation)
- Watchlist greentheo/caliper: HTTP 404 from api.github.com/repos/greentheo/caliper; source not collected (earlier attempt in this observation)
- Watchlist kralik43/fea-studio: HTTP 404 from api.github.com/repos/kralik43/fea-studio; source not collected (earlier attempt in this observation)
- Watchlist d-onworks/free-sketch: HTTP 404 from api.github.com/repos/d-onworks/free-sketch; source not collected (earlier attempt in this observation)
- Watchlist bit-spirit/unmesh: HTTP 404 from api.github.com/repos/bit-spirit/unmesh; source not collected (earlier attempt in this observation)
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
- Watchlist bsmediavn/studio-agent: HTTP 404 from api.github.com/repos/bsmediavn/studio-agent; source not collected (earlier attempt in this observation)
- Watchlist ludovic111/kimchi: HTTP 404 from api.github.com/repos/ludovic111/kimchi; source not collected (earlier attempt in this observation)
- Watchlist qervas/ohao_engine: HTTP 404 from api.github.com/repos/qervas/ohao_engine; source not collected (earlier attempt in this observation)
- Watchlist bit-spirit/unmesh: HTTP 404 from api.github.com/repos/bit-spirit/unmesh; source not collected (earlier attempt in this observation)
- Watchlist noah-hardy/gesture: HTTP 502 from api.github.com/repos/noah-hardy/gesture; source not collected (earlier attempt in this observation)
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
- Watchlist noah-hardy/gesture: HTTP 502 from api.github.com/repos/noah-hardy/gesture; source not collected (earlier attempt in this observation)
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

## OpenEnlarge

Photography, restoration & color · Neural film scan, color and reflection recovery · Images & design · Archives, media restoration & collections

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Develop a roll of scans, heal visible dust in a selected frame, and keep a clean 16-bit master.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/MohaElder/openenlarge/blob/main/LICENSE)
- **Creative results · documented:** The maintainer illustrates a negative and developed print, with a gallery of exports. The technical dust documentation explains a model download and editing the correction mask. The examples differ from an independent comparison on difficult scans. [Source](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source](https://openenlarge.io/) [Source](https://openenlarge.io/docs/zh/tools/crop-dust) [Source](https://openenlarge.io/docs/zh/tools/ai)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source](https://openenlarge.io/) [Source](https://openenlarge.io/docs/zh/tools/crop-dust) [Source](https://openenlarge.io/docs/zh/tools/ai)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/MohaElder/openenlarge/releases/tag/v0.6.0-alpha.7)
- **Independent use · documented:** An independent operator documents converting a roll of 50 MP camera-scanned negatives with v0.5.6 and reports softer fine detail in a documented comparison. Independent use of the scoped dust-healing step remains unverified. [Source](https://github.com/MohaElder/openenlarge/issues/47)
- **Models, services and costs · documented:** BOPBTL, MI-GAN and optional upscaling checkpoints are separate components. The MIT app grant alone does not verify their terms. The reviewed dust and upscaling routes process locally after model downloads. Optional AI Enhance sends a preview to OpenAI and needs its own account, billing and privacy assessment. [Source](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source](https://openenlarge.io/) [Source](https://openenlarge.io/docs/zh/tools/crop-dust) [Source](https://openenlarge.io/docs/zh/tools/ai)

Difficult defects can need manually corrected regions. The current HDR preview is separately marked experimental. Output restoration quality and reproducible setup were not independently verified. Source and documentation review. One earlier independent film-scan comparison reports softness on a specific camera scan. Recheck grain and fine detail in the current output.

### How it uses AI

The editor offers BOPBTL-based film-defect detection with MI-GAN mask inpainting and tiled ONNX enlargement. Film-base calibration and negative inversion use a separate physics-based processing path. [Source](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source](https://openenlarge.io/) [Source](https://openenlarge.io/docs/zh/tools/crop-dust) [Source](https://openenlarge.io/docs/zh/tools/ai)

### Introduction

The editor offers BOPBTL-based film-defect detection with MI-GAN mask inpainting and tiled ONNX enlargement. Film-base calibration and negative inversion use a separate physics-based processing path. [Source 1](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source 2](https://openenlarge.io/) [Source 3](https://openenlarge.io/docs/zh/tools/crop-dust) [Source 4](https://openenlarge.io/docs/zh/tools/ai)

### What it is good for

Develop a roll of scans, heal visible dust in a selected frame, and keep a clean 16-bit master. [Source 1](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source 2](https://openenlarge.io/) [Source 3](https://openenlarge.io/docs/zh/tools/crop-dust) [Source 4](https://openenlarge.io/docs/zh/tools/ai)

### Demo & examples

The maintainer illustrates a negative and developed print, with a gallery of exports. The technical dust documentation explains a model download and editing the correction mask. The examples differ from an independent comparison on difficult scans. [Source 1](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source 2](https://openenlarge.io/) [Source 3](https://openenlarge.io/docs/zh/tools/crop-dust) [Source 4](https://openenlarge.io/docs/zh/tools/ai)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source 2](https://openenlarge.io/) [Source 3](https://openenlarge.io/docs/zh/tools/crop-dust) [Source 4](https://openenlarge.io/docs/zh/tools/ai)

1. Use the stable installer for the selected OS from the project releases.
2. Launch the desktop editor and open a roll folder.
3. In the dust panel, download the documented model assets before applying automatic correction.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source 2](https://openenlarge.io/) [Source 3](https://openenlarge.io/docs/zh/tools/crop-dust) [Source 4](https://openenlarge.io/docs/zh/tools/ai)

1. Import a single roll and inspect the calibrated film-base sample.
2. On a frame with visible dust, examine proposed repair regions and correct the mask.
3. Compare the repaired preview against the original at full size, then export a 16-bit TIFF.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source 2](https://openenlarge.io/) [Source 3](https://openenlarge.io/docs/zh/tools/crop-dust) [Source 4](https://openenlarge.io/docs/zh/tools/ai)

- **Hardware:** The project documents Apple Silicon for its macOS installer. The scoped documentation gives no universal RAM, VRAM or storage minimum for every ONNX route.
- **Software:** Tauri desktop editor. Source builds cite stable Rust, Node.js 18 or newer and Tauri OS prerequisites. Model assets are downloaded separately as needed.
- **Platforms:** The README lists macOS Apple Silicon DMG, Windows MSI/EXE and Linux AppImage/DEB. The optional HDR route has narrower platform evidence.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/MohaElder/openenlarge/blob/main/LICENSE) [Source 2](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source 3](https://openenlarge.io/) [Source 4](https://openenlarge.io/docs/zh/tools/crop-dust) [Source 5](https://openenlarge.io/docs/zh/tools/ai)

- **Code:** MIT
- **Weights:** BOPBTL, MI-GAN and optional upscaling checkpoints are separate components. The MIT app grant alone does not verify their terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The reviewed dust and upscaling routes process locally after model downloads. Optional AI Enhance sends a preview to OpenAI and needs its own account, billing and privacy assessment.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source 2](https://openenlarge.io/) [Source 3](https://openenlarge.io/docs/zh/tools/crop-dust) [Source 4](https://openenlarge.io/docs/zh/tools/ai)

### Limitations

Difficult defects can need manually corrected regions. The current HDR preview is separately marked experimental. Output restoration quality and reproducible setup were not independently verified. One earlier independent film-scan comparison reports softness on a specific camera scan. Recheck grain and fine detail in the current output. [Source 1](https://github.com/MohaElder/openenlarge/blob/main/README.md) [Source 2](https://openenlarge.io/) [Source 3](https://openenlarge.io/docs/zh/tools/crop-dust) [Source 4](https://openenlarge.io/docs/zh/tools/ai) [Source 5](https://github.com/MohaElder/openenlarge/issues/47)

### Get the tool

- [Repository](https://github.com/MohaElder/openenlarge)
- [Documentation](https://github.com/MohaElder/openenlarge/blob/main/README.md)

## Macolorize

Photography, restoration & color · Neural film scan, color and reflection recovery · Images & design

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Restore a family-print or historical-photo scan locally while preserving a 16-bit master and a sidecar for later edits.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/tpenzkofer/Macolorize/blob/main/LICENSE)
- **Creative results · documented:** The maintainer presents restoration and enlargement of a public-domain Lincoln portrait and publishes footprint measurements for different scan sizes. Those figures describe the author’s settings and hardware. [Source](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/tpenzkofer/Macolorize/releases/tag/v1.3.0)
- **Independent use · verified:** A user describes using the app on high-resolution TIFF scans and supplies comparative output. The maintainer subsequently describes preview, grain and dust-stage changes in the same thread. [Source](https://github.com/tpenzkofer/Macolorize/issues/1)
- **Models, services and costs · documented:** The author describes converted weights with their upstream notices. Review individual model files, implementations and any additional distribution terms separately from the MIT repository. Documented pipeline inference uses the local machine after model installation, with bandwidth and storage costs. No API key is specified for the scoped route. [Source](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)

Face restoration may reconstruct details. Use preservation, consent and visual review appropriate to the source material. Author performance notes do not establish results on other scans. Source and documentation review. A user reported preview and output differences on large TIFFs. The maintainer’s later versions describe fixes. Compare a current preview and exported master on the intended scan.

### How it uses AI

The native editor uses learned models for dust and scratch repair, GFPGAN face restoration, DDColor colorization, denoising and learned enlargement. Core ML runs the documented Apple Silicon path. [Source](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)

### Introduction

The native editor uses learned models for dust and scratch repair, GFPGAN face restoration, DDColor colorization, denoising and learned enlargement. Core ML runs the documented Apple Silicon path. [Source 1](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)

### What it is good for

Restore a family-print or historical-photo scan locally while preserving a 16-bit master and a sidecar for later edits. [Source 1](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)

### Demo & examples

The maintainer presents restoration and enlargement of a public-domain Lincoln portrait and publishes footprint measurements for different scan sizes. Those figures describe the author’s settings and hardware. [Source 1](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)

1. Obtain the maintainer’s DMG from the release page and install it on a supported Mac.
2. Open the inspector and download the model pack or import the published Models ZIP.
3. Use a copy of a high-bit-depth scan on the first pass.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)

1. Load one 16-bit TIFF and enable a single damage-repair stage.
2. Check the before and after around eyes, grain and thin marks before adding colorization or denoise.
3. Preserve the original and export the supported non-destructive TIFF result.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)

- **Hardware:** Apple Silicon M1 or later. The author reports about 3.3 GB peak for an enabled pipeline on a 6 MP input and recommends 8 GB for ordinary interactive use. The model download is described as about 1.4 GB.
- **Software:** macOS 15 or later. Source-build instructions specify Xcode 16+, XcodeGen and uv for model conversion. The release route uses the separately installed model pack.
- **Platforms:** Native macOS on Apple Silicon. Windows, Linux, browser and Intel Mac packages are not documented for this guide.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/tpenzkofer/Macolorize/blob/main/LICENSE) [Source 2](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)

- **Code:** MIT
- **Weights:** The author describes converted weights with their upstream notices. Review individual model files, implementations and any additional distribution terms separately from the MIT repository.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Documented pipeline inference uses the local machine after model installation, with bandwidth and storage costs. No API key is specified for the scoped route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)

### Limitations

Face restoration may reconstruct details. Use preservation, consent and visual review appropriate to the source material. Author performance notes do not establish results on other scans. A user reported preview and output differences on large TIFFs. The maintainer’s later versions describe fixes. Compare a current preview and exported master on the intended scan. [Source 1](https://github.com/tpenzkofer/Macolorize/blob/main/README.md) [Source 2](https://github.com/tpenzkofer/Macolorize/issues/1)

### Get the tool

- [Repository](https://github.com/tpenzkofer/Macolorize)
- [Documentation](https://github.com/tpenzkofer/Macolorize/blob/main/README.md)

## TheUnduster

Photography, restoration & color · Neural film scan, color and reflection recovery · Archives, media restoration & collections

First complete Scout guide for this tool.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Manually mark a damaged area on a film scan and assess a model-assisted heal on a duplicate image.

Evidence checked: 2026-11-29. No local execution implied.

Why Experimental: The maintainer states that the shipped defect detector is a development fixture and that training and validation on real film are unfinished. https://github.com/acornelissen/TheUnduster/blob/main/README.md

- **Open-source software license · verified:** Read all GPLv3 sections and the application appendix. The archive uses the FSF license link in its example footer and supplies the ordinary copyright example. No additional operative restriction appeared. [Source](https://github.com/acornelissen/TheUnduster/blob/main/LICENSE)
- **Creative results · documented:** The project publishes interface screenshots for a loaded roll and defect markers. These show the workflow controls. The maintainer explicitly says the current fixture detector cannot establish real-dust detection quality. [Source](https://github.com/acornelissen/TheUnduster/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/acornelissen/TheUnduster/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** LaMa’s pinned Hugging Face checkpoint and the fixture detector are separately governed artifacts. Software GPL terms do not decide their data or weight permissions. Model inference is on-device with a one-time download for LaMa. Local storage grows with per-roll cache and undo state. [Source](https://github.com/acornelissen/TheUnduster/blob/main/README.md)

Do not infer actual automatic detection performance from the fixture. Its manual cleanup and automated-detection stages are separate. Source and documentation review.

### How it uses AI

The healing path uses a pinned LaMa ONNX checkpoint for larger defects, with classical fallback before download. Its learned defect-detection pipeline currently ships with a development fixture. [Source](https://github.com/acornelissen/TheUnduster/blob/main/README.md)

### Introduction

The healing path uses a pinned LaMa ONNX checkpoint for larger defects, with classical fallback before download. Its learned defect-detection pipeline currently ships with a development fixture. [Source 1](https://github.com/acornelissen/TheUnduster/blob/main/README.md)

### What it is good for

Manually mark a damaged area on a film scan and assess a model-assisted heal on a duplicate image. [Source 1](https://github.com/acornelissen/TheUnduster/blob/main/README.md)

### Demo & examples

The project publishes interface screenshots for a loaded roll and defect markers. These show the workflow controls. The maintainer explicitly says the current fixture detector cannot establish real-dust detection quality. [Source 1](https://github.com/acornelissen/TheUnduster/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/acornelissen/TheUnduster/blob/main/README.md)

1. On the documented Apple Silicon macOS route, obtain the source and review the toolchain and app manifest.
2. Set up the pinned mise-managed Node and Rust tools and follow the app build instructions.
3. In the retreatment workflow, install the pinned LaMa asset when prompted.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/acornelissen/TheUnduster/blob/main/README.md)

1. Open a small folder of duplicated scans.
2. Mark one obvious defect manually and apply the heal, then compare adjacent edges and grain with the scan.
3. Inspect the exported copy and retain the per-roll state if it helps future comparison.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/acornelissen/TheUnduster/blob/main/README.md)

- **Hardware:** Apple Silicon is the stated target. The healing checkpoint is about 207 MB in the README. No universal RAM or VRAM minimum is documented.
- **Software:** Node 22, stable Rust and the Tauri 2/Svelte app for the source route. Training dependencies are a separate Python 3.12 and uv workflow.
- **Platforms:** Apple Silicon macOS first, with a documented inference CPU fallback. Other production packages are not established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/acornelissen/TheUnduster/blob/main/LICENSE) [Source 2](https://github.com/acornelissen/TheUnduster/blob/main/README.md)

- **Code:** GPL-3.0
- **Weights:** LaMa’s pinned Hugging Face checkpoint and the fixture detector are separately governed artifacts. Software GPL terms do not decide their data or weight permissions.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Model inference is on-device with a one-time download for LaMa. Local storage grows with per-roll cache and undo state.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/acornelissen/TheUnduster/blob/main/README.md)

### Limitations

Do not infer actual automatic detection performance from the fixture. Its manual cleanup and automated-detection stages are separate. [Source 1](https://github.com/acornelissen/TheUnduster/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/acornelissen/TheUnduster)
- [Documentation](https://github.com/acornelissen/TheUnduster/blob/main/README.md)

## Pixelift

Photography, restoration & color · Neural film scan, color and reflection recovery · Images & design

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Clean up a batch of Linux workstation scans and compare a restored result at crop level before export.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read the full MIT permission and disclaimer, followed by BSD 3-Clause attribution for reimplemented neural architectures. The notices explicitly discuss separate Real-ESRGAN weight provenance. [Source](https://github.com/eman003/pixelift/blob/main/LICENSE)
- **Creative results · documented:** The README describes a before-and-after viewer and a first-run model test. These document where to inspect a result. No independent comparison across the listed accelerators was obtained. [Source](https://github.com/eman003/pixelift/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/eman003/pixelift/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/eman003/pixelift/releases/tag/v1.9.0)
- **Independent use · verified:** An independent user documents processing older slide scans and reports cases where darker color originals were classified as monochrome. [Source](https://github.com/eman003/pixelift/issues/2)
- **Models, services and costs · documented:** Model files are fetched separately. The top-level MIT grant includes a BSD 3-Clause architecture notice and treats Real-ESRGAN weights separately. Verify each selected restoration checkpoint. There is a locally running CPU option. Accelerator setup can require separately installed drivers. Download and output storage remain local costs. [Source](https://github.com/eman003/pixelift/blob/main/README.md)

Large scale factors and acceleration vary by device. Do not infer an improvement to every input or a fixed VRAM minimum from the packaging docs. Source and documentation review. The open issue gives a first-hand example of a dark color slide being routed to B&W processing. Inspect automatically selected color treatment before running a batch.

### How it uses AI

The local editor uses learned models for face and scratch restoration, colorization and Real-ESRGAN enlargement. Traditional color, grain and output controls remain separate. [Source](https://github.com/eman003/pixelift/blob/main/README.md)

### Introduction

The local editor uses learned models for face and scratch restoration, colorization and Real-ESRGAN enlargement. Traditional color, grain and output controls remain separate. [Source 1](https://github.com/eman003/pixelift/blob/main/README.md)

### What it is good for

Clean up a batch of Linux workstation scans and compare a restored result at crop level before export. [Source 1](https://github.com/eman003/pixelift/blob/main/README.md)

### Demo & examples

The README describes a before-and-after viewer and a first-run model test. These document where to inspect a result. No independent comparison across the listed accelerators was obtained. [Source 1](https://github.com/eman003/pixelift/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/eman003/pixelift/blob/main/README.md)

1. On Ubuntu 24.04 use the project’s DEB release or the documented AppImage route.
2. Install the GTK/Python desktop requirements for the chosen packaging path.
3. Choose the CPU-first path for a small test, then configure an optional accelerator only if needed.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/eman003/pixelift/blob/main/README.md)

1. Open one scan and choose Restore in the Enhance tab.
2. Compare a scratch and face edge with the original before adding colorization or enlargement.
3. Export a separate file and record the selected model for later batches.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/eman003/pixelift/blob/main/README.md)

- **Hardware:** The project recommends 8 GB RAM and estimates about 1 GB disk for the CPU app with additional space per model. Very large exports may need more memory.
- **Software:** Ubuntu 24.04 or a route with Python 3.12+, GTK 4.12+ and libadwaita 1.5+. The release bundles or source route use PyTorch, with optional ffmpeg and accelerator packages.
- **Platforms:** Linux desktop and CLI. NVIDIA CUDA, AMD ROCm and Intel XPU are documented optional configurations. Other desktop OS support is not established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/eman003/pixelift/blob/main/LICENSE) [Source 2](https://github.com/eman003/pixelift/blob/main/README.md)

- **Code:** MIT
- **Weights:** Model files are fetched separately. The top-level MIT grant includes a BSD 3-Clause architecture notice and treats Real-ESRGAN weights separately. Verify each selected restoration checkpoint.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** There is a locally running CPU option. Accelerator setup can require separately installed drivers. Download and output storage remain local costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/eman003/pixelift/blob/main/README.md)

### Limitations

Large scale factors and acceleration vary by device. Do not infer an improvement to every input or a fixed VRAM minimum from the packaging docs. The open issue gives a first-hand example of a dark color slide being routed to B&W processing. Inspect automatically selected color treatment before running a batch. [Source 1](https://github.com/eman003/pixelift/blob/main/README.md) [Source 2](https://github.com/eman003/pixelift/issues/2)

### Get the tool

- [Repository](https://github.com/eman003/pixelift)
- [Documentation](https://github.com/eman003/pixelift/blob/main/README.md)

## nobg

Images & design · Photography, restoration & color · Video, animation & film · VFX, compositing & relighting

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Create transparent product or portrait cutouts and inspect hair edges before adding a new background.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read the entire Apache 2.0 document, including copyright, patent, redistribution and warranty provisions. The appendix names Feyn in the copyright notice. The separate model cards remain separate evidence. [Source](https://github.com/feyninc/nobg/blob/main/LICENSE)
- **Creative results · documented:** The publisher documents RGBA cutouts, raw alpha tensors and batch input. PyPI examples show the intended foreground refinement. Its ComfyUI Registry listing documents a different host path and version. [Source](https://github.com/feyninc/nobg/blob/main/README.md) [Source](https://pypi.org/project/nobg/) [Source](https://huggingface.co/feyninc/FeyNobg) [Source](https://registry.comfy.org/nodes/nobg)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/feyninc/nobg/blob/main/README.md) [Source](https://pypi.org/project/nobg/) [Source](https://huggingface.co/feyninc/FeyNobg) [Source](https://registry.comfy.org/nodes/nobg)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/feyninc/nobg/releases/tag/0.3.2)
- **Independent use · documented:** A public third-party issue presents portrait and edge screenshots. The post provides limited detail about the exact checkpoint, settings and setup. [Source](https://github.com/feyninc/nobg/issues/3)
- **Models, services and costs · documented:** The FeyNobg model card lists Apache 2.0 for the selected checkpoint. Alternative model families have distinct terms and SAM3 additionally has a gated Hub path. The sampled path runs locally after fetching the selected checkpoint. Accelerator, storage and bandwidth costs depend on scale. No paid API is specified for this example. [Source](https://github.com/feyninc/nobg/blob/main/README.md) [Source](https://pypi.org/project/nobg/) [Source](https://huggingface.co/feyninc/FeyNobg) [Source](https://registry.comfy.org/nodes/nobg)

Hair, reflections and motion blur can still require manual cleanup. Published examples and documented APIs are not independent evidence of batch output or setup reliability. Source and documentation review. A user’s issue shows concerns about hair edges. The exact checkpoint and setup behind the images remain unverified.

### How it uses AI

The Python library uses a selected model to predict an alpha matte. A separate foreground-refinement operation estimates colors in partly transparent pixels, which can reduce a fringe when compositing onto another background. [Source](https://github.com/feyninc/nobg/blob/main/README.md) [Source](https://pypi.org/project/nobg/) [Source](https://huggingface.co/feyninc/FeyNobg) [Source](https://registry.comfy.org/nodes/nobg)

### Introduction

The Python library uses a selected model to predict an alpha matte. A separate foreground-refinement operation estimates colors in partly transparent pixels, which can reduce a fringe when compositing onto another background. [Source 1](https://github.com/feyninc/nobg/blob/main/README.md) [Source 2](https://pypi.org/project/nobg/) [Source 3](https://huggingface.co/feyninc/FeyNobg) [Source 4](https://registry.comfy.org/nodes/nobg)

### What it is good for

Create transparent product or portrait cutouts and inspect hair edges before adding a new background. [Source 1](https://github.com/feyninc/nobg/blob/main/README.md) [Source 2](https://pypi.org/project/nobg/) [Source 3](https://huggingface.co/feyninc/FeyNobg) [Source 4](https://registry.comfy.org/nodes/nobg)

### Demo & examples

The publisher documents RGBA cutouts, raw alpha tensors and batch input. PyPI examples show the intended foreground refinement. Its ComfyUI Registry listing documents a different host path and version. [Source 1](https://github.com/feyninc/nobg/blob/main/README.md) [Source 2](https://pypi.org/project/nobg/) [Source 3](https://huggingface.co/feyninc/FeyNobg) [Source 4](https://registry.comfy.org/nodes/nobg)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/feyninc/nobg/blob/main/README.md) [Source 2](https://pypi.org/project/nobg/) [Source 3](https://huggingface.co/feyninc/FeyNobg) [Source 4](https://registry.comfy.org/nodes/nobg)

1. Prepare an isolated Python environment with a supported build of PyTorch and torchvision.
2. Install the nobg distribution from the publisher’s package page.
3. Select and download the documented FeyNobg model for the sample workflow.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/feyninc/nobg/blob/main/README.md) [Source 2](https://pypi.org/project/nobg/) [Source 3](https://huggingface.co/feyninc/FeyNobg) [Source 4](https://registry.comfy.org/nodes/nobg)

1. Pass one photo to AutoModel.process and save the returned cutout as PNG.
2. Compare the raw alpha or preview on a contrasting background.
3. Check translucent edges and enable the documented refinement when needed, then test a small batch.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/feyninc/nobg/blob/main/README.md) [Source 2](https://pypi.org/project/nobg/) [Source 3](https://huggingface.co/feyninc/FeyNobg) [Source 4](https://registry.comfy.org/nodes/nobg)

- **Hardware:** Documentation lists CPU, CUDA and ROCm wheel choices. There is no universal system memory or VRAM minimum for the supported models.
- **Software:** Python 3.10 or newer, torch 2.0 or newer and torchvision 0.15 or newer. The package exposes separate optional dependencies for ONNX and plugin routes.
- **Platforms:** Python documented route. OS and device compatibility depend on the selected PyTorch wheel and checkpoint. Constrain ComfyUI to the registry release’s stated interface.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/feyninc/nobg/blob/main/LICENSE) [Source 2](https://github.com/feyninc/nobg/blob/main/README.md) [Source 3](https://pypi.org/project/nobg/) [Source 4](https://huggingface.co/feyninc/FeyNobg) [Source 5](https://registry.comfy.org/nodes/nobg)

- **Code:** Apache-2.0
- **Weights:** The FeyNobg model card lists Apache 2.0 for the selected checkpoint. Alternative model families have distinct terms and SAM3 additionally has a gated Hub path.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The sampled path runs locally after fetching the selected checkpoint. Accelerator, storage and bandwidth costs depend on scale. No paid API is specified for this example.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/feyninc/nobg/blob/main/README.md) [Source 2](https://pypi.org/project/nobg/) [Source 3](https://huggingface.co/feyninc/FeyNobg) [Source 4](https://registry.comfy.org/nodes/nobg)

### Limitations

Hair, reflections and motion blur can still require manual cleanup. Published examples and documented APIs are not independent evidence of batch output or setup reliability. A user’s issue shows concerns about hair edges. The exact checkpoint and setup behind the images remain unverified. [Source 1](https://github.com/feyninc/nobg/blob/main/README.md) [Source 2](https://pypi.org/project/nobg/) [Source 3](https://huggingface.co/feyninc/FeyNobg) [Source 4](https://registry.comfy.org/nodes/nobg) [Source 5](https://github.com/feyninc/nobg/issues/3)

### Get the tool

- [Repository](https://github.com/feyninc/nobg)
- [Documentation](https://github.com/feyninc/nobg/blob/main/README.md)

## One-to-All Animation

Model-assisted rotoscoping and character animation · Motion capture & character animation · Avatars, digital humans & lip sync · Video, animation & film

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a short pose-guided animation from an original character reference and a compatible motion clip.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/ssj9596/One-to-All-Animation/blob/main/LICENSE)
- **Creative results · documented:** The CVPR paper shows examples and evaluations of character motion transfer. The source repository includes example input routes and scripts. These support review of the workflow but not an independent reproduction. [Source](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · verified:** An independent operator documents a pose-driven animation run, with an example, preprocessing configuration and the unexpected change in character identity. The maintainer discusses pose alignment and the scope of the limitation. [Source](https://github.com/ssj9596/One-to-All-Animation/issues/19)
- **Models, services and costs · documented:** The Apache 2.0 code grant covers software. Review terms at each pretrained and checkpoint source, the input reference and motion material before redistribution or production use. A locally configured environment bears the GPU, storage and model-download cost. The cited source route does not specify a paid hosted API. [Source](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)

Different body proportions and partly occluded motion can change output. Test cropped or stylized characters before planning an animation sequence. Source and documentation review. Older first-hand tests report character drift with close crops or angles. The cited thread covers those specific configurations.

### How it uses AI

The released inference pipeline animates an image from driving motion while accounting for differing proportions and alignment. Preprocessing prepares pose input for selected 1.3B and 14B model checkpoints. [Source](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)

### Introduction

The released inference pipeline animates an image from driving motion while accounting for differing proportions and alignment. Preprocessing prepares pose input for selected 1.3B and 14B model checkpoints. [Source 1](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source 2](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)

### What it is good for

Prototype a short pose-guided animation from an original character reference and a compatible motion clip. [Source 1](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source 2](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)

### Demo & examples

The CVPR paper shows examples and evaluations of character motion transfer. The source repository includes example input routes and scripts. These support review of the workflow but not an independent reproduction. [Source 1](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source 2](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source 2](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)

1. Prepare the documented Conda Python 3.12 environment.
2. Use the repository’s PyTorch 2.5.1 and matching CUDA dependency route, then install its pinned requirements.
3. Review the download scripts and select the documented checkpoint before testing inference.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source 2](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)

1. Use the provided example or a rights-cleared still and short driving clip.
2. Run the documented preprocessing to prepare aligned input.
3. Choose a smaller documented checkpoint for an initial comparison and inspect silhouette, limbs and temporal consistency.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source 2](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)

- **Hardware:** The reference setup uses CUDA and notes optional flash attention. No single universal hardware minimum was verified for all variants.
- **Software:** Conda, Python 3.12, PyTorch 2.5.1, torchvision 0.20.1 and torchaudio 2.5.1 are the cited reference environment. The model downloads are separate.
- **Platforms:** The docs specify a Python/CUDA reference route. Native mobile, Mac and browser inference support are not documented in the source reviewed.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/ssj9596/One-to-All-Animation/blob/main/LICENSE) [Source 2](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source 3](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)

- **Code:** Apache-2.0
- **Weights:** The Apache 2.0 code grant covers software. Review terms at each pretrained and checkpoint source, the input reference and motion material before redistribution or production use.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** A locally configured environment bears the GPU, storage and model-download cost. The cited source route does not specify a paid hosted API.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source 2](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html)

### Limitations

Different body proportions and partly occluded motion can change output. Test cropped or stylized characters before planning an animation sequence. Older first-hand tests report character drift with close crops or angles. The cited thread covers those specific configurations. [Source 1](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md) [Source 2](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_One-to-All_Animation_Alignment-Free_Character_Animation_and_Image_Pose_Transfer_CVPR_2026_paper.html) [Source 3](https://github.com/ssj9596/One-to-All-Animation/issues/19)

### Get the tool

- [Repository](https://github.com/ssj9596/One-to-All-Animation)
- [Documentation](https://github.com/ssj9596/One-to-All-Animation/blob/main/README.md)

## Realtime Whisper Caption Overlay

Accessible live captions and signed media · Accessible media & assistive creation · Performance, projection & stage media · Video, animation & film

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Preview English livestream dialogue with a local caption overlay and optional Japanese subtitles during a rehearsal.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/kenkiti/app-realtime-whisper/blob/main/LICENSE)
- **Creative results · documented:** The Japanese author documentation describes a foreground overlay and the controls for the modern and classic interfaces. Caption delay and translation fidelity remain unverified for the reader’s material. [Source](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source](https://huggingface.co/ggerganov/whisper.cpp)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source](https://huggingface.co/ggerganov/whisper.cpp)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Whisper variants and the optional Argos model are separate downloads with their own distribution terms. The MIT app license covers the application. Audio and text remain on the machine in the documented route. Initial model acquisition requires network access. No transcription service key is required for this workflow. [Source](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source](https://huggingface.co/ggerganov/whisper.cpp)

English-to-Japanese is the documented translation route. Test background sound, overlap and delay before relying on the result. Translation can mishear names or jargon. Source and documentation review.

### How it uses AI

The Windows app captures playback audio using WASAPI loopback, converts speech with whisper.cpp and can pass English text through an Argos Translate English-to-Japanese model. It overlaps input chunks to improve transitions. [Source](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source](https://huggingface.co/ggerganov/whisper.cpp)

### Introduction

The Windows app captures playback audio using WASAPI loopback, converts speech with whisper.cpp and can pass English text through an Argos Translate English-to-Japanese model. It overlaps input chunks to improve transitions. [Source 1](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source 2](https://huggingface.co/ggerganov/whisper.cpp)

### What it is good for

Preview English livestream dialogue with a local caption overlay and optional Japanese subtitles during a rehearsal. [Source 1](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source 2](https://huggingface.co/ggerganov/whisper.cpp)

### Demo & examples

The Japanese author documentation describes a foreground overlay and the controls for the modern and classic interfaces. Caption delay and translation fidelity remain unverified for the reader’s material. [Source 1](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source 2](https://huggingface.co/ggerganov/whisper.cpp)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source 2](https://huggingface.co/ggerganov/whisper.cpp)

1. Set up the documented Python environment on Windows 10 or 11.
2. Provide the compatible whisper.cpp Vulkan CLI build and a ggml English model in the documented paths.
3. Start the Tkinter interface or install the MSVC Rust, Node.js and WebView2 prerequisites for the Tauri version.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source 2](https://huggingface.co/ggerganov/whisper.cpp)

1. Play a short English test segment and select the correct speaker loopback device.
2. Start local transcription and inspect the overlay timing against the original sound.
3. Enable the optional Japanese model and compare a few passages before using the overlay live.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source 2](https://huggingface.co/ggerganov/whisper.cpp)

- **Hardware:** The source describes CPU and Vulkan GPU paths, including AMD intent. It recommends GPU acceleration for practical speed and does not give a minimum VRAM or RAM figure.
- **Software:** Windows WASAPI, Python 3, PyAudioWPatch, whisper.cpp and a compatible ggml file. Optional Argos Translate and the Tauri UI have their own prerequisites.
- **Platforms:** Windows 10/11. The source explicitly depends on WASAPI loopback and does not document other OS ports.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/kenkiti/app-realtime-whisper/blob/main/LICENSE) [Source 2](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source 3](https://huggingface.co/ggerganov/whisper.cpp)

- **Code:** MIT
- **Weights:** Whisper variants and the optional Argos model are separate downloads with their own distribution terms. The MIT app license covers the application.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Audio and text remain on the machine in the documented route. Initial model acquisition requires network access. No transcription service key is required for this workflow.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source 2](https://huggingface.co/ggerganov/whisper.cpp)

### Limitations

English-to-Japanese is the documented translation route. Test background sound, overlap and delay before relying on the result. Translation can mishear names or jargon. [Source 1](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md) [Source 2](https://huggingface.co/ggerganov/whisper.cpp)

### Get the tool

- [Repository](https://github.com/kenkiti/app-realtime-whisper)
- [Documentation](https://github.com/kenkiti/app-realtime-whisper/blob/main/README.md)

## MYStudio

Storyboarding, narrative & comics · Video, animation & film · Audio, music & voice · Editing, captions & post-production

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Turn one approved story beat into a reviewable storyboard, image candidate and edit-ready shot in a locally managed project.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read the entire AGPLv3 file including section 13 network source obligations. The reference text comparison found HTTPS substitutions in links. The model and renderer assets retain distinct terms. [Source](https://github.com/xinzhuzi/MYStudio/blob/main/LICENSE)
- **Creative results · documented:** The Chinese documentation shows the project layout, storyboard and managed model interface. It distinguishes local or cloud generation and supplies setup material. No independent shot-quality comparison was established. [Source](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/xinzhuzi/MYStudio/releases/tag/v0.0.3)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The AGPL software grant does not carry over to ComfyUI node packs, language/visual weights, voice models, clips or whichever cloud providers are enabled. Local inference requires compatible compute, disk and model downloads. Cloud generation needs its own credentials and may incur usage, storage or renderer costs. [Source](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)

Choose the deployment and generation route before estimating hardware. Keep narrative consistency, visual quality and voice permissions under human review. Source and documentation review.

### How it uses AI

The desktop tool connects script and storyboard management to managed ComfyUI image/video inference and other local or cloud-generation routes. It provides shot-level asset review and ties candidate clips back to the project. [Source](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)

### Introduction

The desktop tool connects script and storyboard management to managed ComfyUI image/video inference and other local or cloud-generation routes. It provides shot-level asset review and ties candidate clips back to the project. [Source 1](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)

### What it is good for

Turn one approved story beat into a reviewable storyboard, image candidate and edit-ready shot in a locally managed project. [Source 1](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)

### Demo & examples

The Chinese documentation shows the project layout, storyboard and managed model interface. It distinguishes local or cloud generation and supplies setup material. No independent shot-quality comparison was established. [Source 1](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)

1. Choose the official Apple Silicon macOS or Windows installer for the scoped workflow.
2. For local generation, configure the app’s documented Python runtime, then provision the managed ComfyUI engine and selected models.
3. Review the engine and model readiness checks before generating real material.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)

1. Create a small project and enter a one-shot brief with a rights-cleared character reference.
2. Generate and compare storyboard or keyframe candidates using one configured route.
3. Approve a shot, retain alternatives and inspect the assembled edit before export.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)

- **Hardware:** The docs distinguish cloud use from per-model local GPU requirements. They cite 8 GB minimum VRAM for the Windows local CUDA TTS route, which does not generalize to other tasks.
- **Software:** Desktop application with separately downloaded Python and ComfyUI runtime for local generation, renderer and selected model assets.
- **Platforms:** Apple Silicon macOS and Windows 10/11 are documented. The source distinguishes native MLX features on Apple Silicon and CUDA-dependent Windows capabilities. Linux desktop package parity is not established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/xinzhuzi/MYStudio/blob/main/LICENSE) [Source 2](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)

- **Code:** AGPL-3.0
- **Weights:** The AGPL software grant does not carry over to ComfyUI node packs, language/visual weights, voice models, clips or whichever cloud providers are enabled.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local inference requires compatible compute, disk and model downloads. Cloud generation needs its own credentials and may incur usage, storage or renderer costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)

### Limitations

Choose the deployment and generation route before estimating hardware. Keep narrative consistency, visual quality and voice permissions under human review. [Source 1](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/xinzhuzi/MYStudio)
- [Documentation](https://github.com/xinzhuzi/MYStudio/blob/main/README.md)

## AI Drama Desk

Storyboarding, narrative & comics · Video, animation & film · Editing, captions & post-production

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Translate an existing Markdown shot list into reviewable keyframes and image-to-video candidates before editorial handoff.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Gitruck/ai-drama-desk/blob/main/LICENSE)
- **Creative results · documented:** The maintainer’s documented mock mode and portable launcher illustrate import, mock generation and export. Real provider results were not independently confirmed. [Source](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Gitruck/ai-drama-desk/releases/tag/v0.2.0-beta.1)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT software grant is separate from PixMind usage terms and the ComfyUI node and model assets needed to run the local route. Mock mode has no model-call charges. Real cloud inference uses the chosen provider account, and local use adds model downloads and hardware costs. [Source](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)

Mock output confirms project plumbing only. Real generation cost, provider data handling and shot quality depend on the selected route. Source and documentation review.

### How it uses AI

The tool organizes shot records, keyframe generation and image-to-video tasks around either the documented PixMind provider or an optional local ComfyUI engine. The mock route exercises project state without claiming model output. [Source](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)

### Introduction

The tool organizes shot records, keyframe generation and image-to-video tasks around either the documented PixMind provider or an optional local ComfyUI engine. The mock route exercises project state without claiming model output. [Source 1](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)

### What it is good for

Translate an existing Markdown shot list into reviewable keyframes and image-to-video candidates before editorial handoff. [Source 1](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)

### Demo & examples

The maintainer’s documented mock mode and portable launcher illustrate import, mock generation and export. Real provider results were not independently confirmed. [Source 1](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)

1. Obtain the project’s linked Windows x64 portable package and unpack it in a workspace.
2. For a workflow check, set up local ffmpeg and select the documented mock engine.
3. Configure PixMind credentials or the separately installed model/runtime when ready for actual generation.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)

1. Import a short shot list and inspect the derived shot records.
2. Exercise keyframe-to-video handoff on a single shot, then compare actual model candidates if a permitted provider is configured.
3. Review the output and its shot provenance before export.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)

- **Hardware:** Mock and cloud paths do not require a local generation GPU in the docs. A specific local-model minimum is not established by the portable launcher description.
- **Software:** Windows x64 portable app. Mock requires ffmpeg, and optional ComfyUI local inference needs the separate runtime and compatible models.
- **Platforms:** Windows x64 portable release is documented. Desktop runtime parity on other systems was not established for this profile.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Gitruck/ai-drama-desk/blob/main/LICENSE) [Source 2](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)

- **Code:** MIT
- **Weights:** The MIT software grant is separate from PixMind usage terms and the ComfyUI node and model assets needed to run the local route.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Mock mode has no model-call charges. Real cloud inference uses the chosen provider account, and local use adds model downloads and hardware costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)

### Limitations

Mock output confirms project plumbing only. Real generation cost, provider data handling and shot quality depend on the selected route. [Source 1](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Gitruck/ai-drama-desk)
- [Documentation](https://github.com/Gitruck/ai-drama-desk/blob/main/README.md)

## Rub Off

Fashion, textiles & wearable media · Fabric, garment and sewing-pattern generation · 3D printing & generative CAD · Photography, restoration & color

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Create a paper pattern study from an overhead photo of a garment beside a known A4 reference sheet.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/vejimil/rub-off/blob/master/LICENSE)
- **Creative results · documented:** The author shows a one-shirt measurement comparison, a printed pattern test and reported errors classifying a sideways hoodie. The accessible sample routes run from retained outputs. [Source](https://github.com/vejimil/rub-off/blob/master/README.md) [Source](https://rub-off.vercel.app/en/sample)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/vejimil/rub-off/blob/master/README.md) [Source](https://rub-off.vercel.app/en/sample)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** SAM 3.1, Muse Spark and Muse Image are used through a separately governed hosted service. The repository’s MIT grant applies to its code. Cached samples need no API call. New segmentation, classification and fabric previews may consume provider credits. [Source](https://github.com/vejimil/rub-off/blob/master/README.md) [Source](https://rub-off.vercel.app/en/sample)

Do not rely on the geometry for fitting or size decisions without manual measurement. Folded sleeves and unusual poses can change the classification. Source and documentation review.

### How it uses AI

SAM 3.1 identifies the garment and parts. Muse Spark proposes garment type, orientation and part classes. The software derives measurements geometrically and drafts the pattern rules from those signals. [Source](https://github.com/vejimil/rub-off/blob/master/README.md) [Source](https://rub-off.vercel.app/en/sample)

### Introduction

SAM 3.1 identifies the garment and parts. Muse Spark proposes garment type, orientation and part classes. The software derives measurements geometrically and drafts the pattern rules from those signals. [Source 1](https://github.com/vejimil/rub-off/blob/master/README.md) [Source 2](https://rub-off.vercel.app/en/sample)

### What it is good for

Create a paper pattern study from an overhead photo of a garment beside a known A4 reference sheet. [Source 1](https://github.com/vejimil/rub-off/blob/master/README.md) [Source 2](https://rub-off.vercel.app/en/sample)

### Demo & examples

The author shows a one-shirt measurement comparison, a printed pattern test and reported errors classifying a sideways hoodie. The accessible sample routes run from retained outputs. [Source 1](https://github.com/vejimil/rub-off/blob/master/README.md) [Source 2](https://rub-off.vercel.app/en/sample)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/vejimil/rub-off/blob/master/README.md) [Source 2](https://rub-off.vercel.app/en/sample)

1. Set up the documented Node project and copy its example configuration.
2. Run the local app and open a cached sample before adding a live model key.
3. For a new garment, obtain and configure authorized Meta Model API access.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/vejimil/rub-off/blob/master/README.md) [Source 2](https://rub-off.vercel.app/en/sample)

1. Photograph a flat, rights-cleared garment from above with a fully visible A4 sheet.
2. Inspect masks, estimated measurements and the drafted seam allowances. Check critical measurements with a tape.
3. Print the test square at actual size and fit a paper proof before cutting.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/vejimil/rub-off/blob/master/README.md) [Source 2](https://rub-off.vercel.app/en/sample)

- **Hardware:** A browser, camera and A4 reference suffice for the documented inputs. The source does not specify local model VRAM because those live calls are remote.
- **Software:** Next.js, Node package dependencies and the Meta Model API for live requests. The cached example needs no generation key.
- **Platforms:** Browser app with documented local Node setup and a project-hosted demo. No native OS package or per-browser support matrix was established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/vejimil/rub-off/blob/master/LICENSE) [Source 2](https://github.com/vejimil/rub-off/blob/master/README.md) [Source 3](https://rub-off.vercel.app/en/sample)

- **Code:** MIT
- **Weights:** SAM 3.1, Muse Spark and Muse Image are used through a separately governed hosted service. The repository’s MIT grant applies to its code.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Cached samples need no API call. New segmentation, classification and fabric previews may consume provider credits.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/vejimil/rub-off/blob/master/README.md) [Source 2](https://rub-off.vercel.app/en/sample)

### Limitations

Do not rely on the geometry for fitting or size decisions without manual measurement. Folded sleeves and unusual poses can change the classification. [Source 1](https://github.com/vejimil/rub-off/blob/master/README.md) [Source 2](https://rub-off.vercel.app/en/sample)

### Get the tool

- [Repository](https://github.com/vejimil/rub-off)
- [Documentation](https://github.com/vejimil/rub-off/blob/master/README.md)

## AI CAD Copilot

3D printing & generative CAD · 3D, reconstruction & assets · Node-based motion graphics and procedural handoffs

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Draft an editable FreeCAD design study with a feature tree and an annotated drawing for human review.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/linye-Del/ai-cad-copilot/blob/main/LICENSE)
- **Creative results · documented:** The project publishes screenshots of recorded FreeCAD GUI sessions, a feature tree and a TechDraw page. Its guide states that there is no prepared demo video. The pictures do not establish manufacturing validation. [Source](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/linye-Del/ai-cad-copilot/releases/tag/v0.2.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The software can optionally use a model-backed review route or legacy DeepSeek agent. The model, application plugins and inference service have separate terms. Running FreeCAD and its local backend does not establish a provider price. Using an optional hosted model may create usage charges. [Source](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)

Structured operations and checks do not certify a part. Source evidence scopes this to a supported prototype design and drawing workflow. Source and documentation review.

### How it uses AI

The application turns natural language into a structured part specification and a CAD operation plan. A companion FreeCAD Workbench applies supported native operations and returns editable document and drawing information. [Source](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)

### Introduction

The application turns natural language into a structured part specification and a CAD operation plan. A companion FreeCAD Workbench applies supported native operations and returns editable document and drawing information. [Source 1](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)

### What it is good for

Draft an editable FreeCAD design study with a feature tree and an annotated drawing for human review. [Source 1](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)

### Demo & examples

The project publishes screenshots of recorded FreeCAD GUI sessions, a feature tree and a TechDraw page. Its guide states that there is no prepared demo video. The pictures do not establish manufacturing validation. [Source 1](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)

1. Obtain the reviewed repository and configure the Windows Python backend environment.
2. Install the documented FreeCAD 1.1.x Workbench add-on and Launch the FastAPI route.
3. Connect the live Workbench to the backend and confirm its connection state.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)

1. Start a benign geometry study with dimensions specified in a short prompt.
2. Inspect the proposed operation plan and confirm the feature tree remains editable.
3. Generate a TechDraw sheet, then check dimensions and material/production decisions in FreeCAD.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)

- **Hardware:** The reference environment is Windows x64. Minimum GPU, VRAM and RAM for an optional model route were not established.
- **Software:** FreeCAD 1.1.x, with 1.1.3 used in the published acceptance notes, Python 3.10–3.12, FastAPI, PySide in the add-on and PowerShell 5.1+ for the scripted Windows path.
- **Platforms:** Windows 10 and 11 x64 in the documented live test and setup. Monitored support on other hosts is unverified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/linye-Del/ai-cad-copilot/blob/main/LICENSE) [Source 2](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)

- **Code:** MIT
- **Weights:** The software can optionally use a model-backed review route or legacy DeepSeek agent. The model, application plugins and inference service have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Running FreeCAD and its local backend does not establish a provider price. Using an optional hosted model may create usage charges.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)

### Limitations

Structured operations and checks do not certify a part. Source evidence scopes this to a supported prototype design and drawing workflow. [Source 1](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/linye-Del/ai-cad-copilot)
- [Documentation](https://github.com/linye-Del/ai-cad-copilot/blob/main/README.md)

## PAWS AI

Storyboarding, narrative & comics · Games & production pipelines · Archives, media restoration & collections

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Play and annotate a rights-cleared classic text adventure with optional model-assisted command interpretation.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/carlosparamio/paws-ai/blob/main/LICENSE)
- **Creative results · documented:** The source documents a local CLI and a browser interface and illustrates launching a supplied or imported Spectrum adventure. It describes the expected model fallback rather than proving every player utterance works. [Source](https://github.com/carlosparamio/paws-ai/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/carlosparamio/paws-ai/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** An optional language-model endpoint and any image-generation service each have their own terms. Adventure snapshots and original text are separately governed. Classic parsing can run locally. Optional AI features use local model compute or a billed endpoint depending on configuration. [Source](https://github.com/carlosparamio/paws-ai/blob/main/README.md)

The model can misinterpret an ambiguous request. Confirm actions against the interpreter state, and check rights to any game input before publishing. Source and documentation review.

### How it uses AI

The Ruby PAWS interpreter can send free-form player input to an optional language-model parser. It maps the returned interpretation to game commands for the original mechanics. Separate optional image-generation and mapping workflows have their own providers. [Source](https://github.com/carlosparamio/paws-ai/blob/main/README.md)

### Introduction

The Ruby PAWS interpreter can send free-form player input to an optional language-model parser. It maps the returned interpretation to game commands for the original mechanics. Separate optional image-generation and mapping workflows have their own providers. [Source 1](https://github.com/carlosparamio/paws-ai/blob/main/README.md)

### What it is good for

Play and annotate a rights-cleared classic text adventure with optional model-assisted command interpretation. [Source 1](https://github.com/carlosparamio/paws-ai/blob/main/README.md)

### Demo & examples

The source documents a local CLI and a browser interface and illustrates launching a supplied or imported Spectrum adventure. It describes the expected model fallback rather than proving every player utterance works. [Source 1](https://github.com/carlosparamio/paws-ai/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/carlosparamio/paws-ai/blob/main/README.md)

1. Use Ruby 3.x and Bundler to install the project dependencies, or choose the documented Docker web UI route.
2. Obtain a compatible adventure snapshot that you can use.
3. Configure an authorized OpenAI-compatible endpoint if using model-assisted input.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/carlosparamio/paws-ai/blob/main/README.md)

1. Start one adventure under the interpreter and confirm the ordinary command route.
2. Try a natural-language variation of a known command and compare the resolved game action.
3. Keep original media rights separate before sharing a replay or generated illustration.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/carlosparamio/paws-ai/blob/main/README.md)

- **Hardware:** The source gives no model-specific hardware minimum for the chosen compatible endpoint. A local endpoint has its own compute terms.
- **Software:** Ruby 3.x and Bundler. Docker is optional for the web UI. Natural-language assistance uses the configured model endpoint.
- **Platforms:** Ruby CLI and documented browser UI. The sources reviewed do not establish supported OS-version minimums.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/carlosparamio/paws-ai/blob/main/LICENSE) [Source 2](https://github.com/carlosparamio/paws-ai/blob/main/README.md)

- **Code:** MIT
- **Weights:** An optional language-model endpoint and any image-generation service each have their own terms. Adventure snapshots and original text are separately governed.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Classic parsing can run locally. Optional AI features use local model compute or a billed endpoint depending on configuration.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/carlosparamio/paws-ai/blob/main/README.md)

### Limitations

The model can misinterpret an ambiguous request. Confirm actions against the interpreter state, and check rights to any game input before publishing. [Source 1](https://github.com/carlosparamio/paws-ai/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/carlosparamio/paws-ai)
- [Documentation](https://github.com/carlosparamio/paws-ai/blob/main/README.md)

## SVGML Studio

Vector graphics, illustration & textures · Typography, fonts & layout · Vector glyph synthesis and scene-text editing · Images & design

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Generate an illustrated SVG study from a prompt or photo and revise its palette or paths in a vector-editing handoff.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/SafaBoy/SVGML/blob/main/LICENSE)
- **Creative results · documented:** The repository documents model discovery, a prompt studio and live palette tools. Its examples describe a reproducible layout to investigate, with no verified quality benchmark for line art or typography. [Source](https://github.com/SafaBoy/SVGML/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/SafaBoy/SVGML/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/SafaBoy/SVGML/releases/tag/v0.1.13)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Model family, checkpoint and prompt or asset rights differ. The open software grant does not expand training-data, hosted service or font terms. Local runs require disk, model downloads and compute. The documented Docker route can reuse an existing host model cache. [Source](https://github.com/SafaBoy/SVGML/blob/main/README.md)

Tracing a raster image can produce complex paths and is distinct from direct SVG token generation. Review for legibility and downstream editability. Source and documentation review.

### How it uses AI

The studio can use a Hugging Face diffusion model to generate a raster image and the Rust vtracer stage to build editable color paths. Other selected routes can use a configured Ollama model or native vector synthesis. [Source](https://github.com/SafaBoy/SVGML/blob/main/README.md)

### Introduction

The studio can use a Hugging Face diffusion model to generate a raster image and the Rust vtracer stage to build editable color paths. Other selected routes can use a configured Ollama model or native vector synthesis. [Source 1](https://github.com/SafaBoy/SVGML/blob/main/README.md)

### What it is good for

Generate an illustrated SVG study from a prompt or photo and revise its palette or paths in a vector-editing handoff. [Source 1](https://github.com/SafaBoy/SVGML/blob/main/README.md)

### Demo & examples

The repository documents model discovery, a prompt studio and live palette tools. Its examples describe a reproducible layout to investigate, with no verified quality benchmark for line art or typography. [Source 1](https://github.com/SafaBoy/SVGML/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/SafaBoy/SVGML/blob/main/README.md)

1. Prepare the documented Docker Compose runtime and review its wrapper scripts and cache mount.
2. Use the CPU or documented NVIDIA route and start the worker and gateway.
3. Select and fetch a model compatible with the chosen workflow.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/SafaBoy/SVGML/blob/main/README.md)

1. Generate one simple illustration with a known model route.
2. Preview the SVG after tracing and inspect path grouping, straight edges and palette.
3. Export the SVG and check it in a separate vector editor before using it in production text.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/SafaBoy/SVGML/blob/main/README.md)

- **Hardware:** The maintainer cites an approximately 11.5 GB ML-worker image before models and cache. The NVIDIA route has separate driver requirements. A universal VRAM minimum is not documented.
- **Software:** Docker Compose, or the documented React, Go, Rust and PyTorch services. An existing Ollama endpoint is optional.
- **Platforms:** Browser front end backed by local services. CPU and NVIDIA CUDA compose routes are documented. Host support beyond those instructions needs checking.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/SafaBoy/SVGML/blob/main/LICENSE) [Source 2](https://github.com/SafaBoy/SVGML/blob/main/README.md)

- **Code:** MIT
- **Weights:** Model family, checkpoint and prompt or asset rights differ. The open software grant does not expand training-data, hosted service or font terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local runs require disk, model downloads and compute. The documented Docker route can reuse an existing host model cache.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/SafaBoy/SVGML/blob/main/README.md)

### Limitations

Tracing a raster image can produce complex paths and is distinct from direct SVG token generation. Review for legibility and downstream editability. [Source 1](https://github.com/SafaBoy/SVGML/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/SafaBoy/SVGML)
- [Documentation](https://github.com/SafaBoy/SVGML/blob/main/README.md)

## Facet

3D, reconstruction & assets · Games & production pipelines · Semantic scene graphs and reusable 3D objects · Vector graphics, illustration & textures

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Compare a styled 2D concept with a textured test mesh and retain provenance for an art-directable asset iteration.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/mcp-tool-shop-org/facet/blob/main/LICENSE)
- **Creative results · documented:** The maintainers document themed asset examples and measured command outputs, with source and tool identity checks. Those examples guide a workflow. They do not establish performance on unrelated meshes. [Source](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/mcp-tool-shop-org/facet/releases/tag/v0.8.1)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT repository terms cover the pipeline. Model weights, source concept art and the selected backend have separate terms. The record tools and locally run scripts need their own environment. Generation can require hosted credits or compatible local hardware, depending on the chosen route. [Source](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)

Review surfaces that a reference view cannot see. Documentation notes historical package breakage. Target a documented compatible version and verify the chosen feature set. Source and documentation review.

### How it uses AI

The documented route synthesizes appearance references and applies their color in 3D texture space with depth and masked inpainting controls. Separate measurement tools track meshes and comparisons without substituting scores for art review. [Source](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)

### Introduction

The documented route synthesizes appearance references and applies their color in 3D texture space with depth and masked inpainting controls. Separate measurement tools track meshes and comparisons without substituting scores for art review. [Source 1](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source 2](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)

### What it is good for

Compare a styled 2D concept with a textured test mesh and retain provenance for an art-directable asset iteration. [Source 1](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source 2](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)

### Demo & examples

The maintainers document themed asset examples and measured command outputs, with source and tool identity checks. Those examples guide a workflow. They do not establish performance on unrelated meshes. [Source 1](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source 2](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source 2](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)

1. Use the repository checkout and published getting-started handbook for the creative pipeline.
2. Choose a supported Blender and Python combination with the documented geometry and image-processing libraries.
3. Configure the selected generation backend and checkpoints separately from the record and measurement servers.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source 2](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)

1. Choose a clean asset whose surface and views can be checked.
2. Generate a styled reference with matching geometry, then inspect projected texture and filled unseen regions.
3. Compare silhouette, seams and hidden surfaces to the reference asset before handoff.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source 2](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)

- **Hardware:** The measurement route has Python and Open3D wheel constraints. Generation hardware and storage depend on the chosen model and reference resolution.
- **Software:** The README describes Blender 5.x and Python 3.11+, numpy, scipy, trimesh, Open3D and Pillow. Package history notes older measurement builds with install issues.
- **Platforms:** The pipeline documents local scripts and Linux CI for a subset. Platform parity for the model, Blender and wheel combinations was not independently established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/mcp-tool-shop-org/facet/blob/main/LICENSE) [Source 2](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source 3](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)

- **Code:** MIT
- **Weights:** The MIT repository terms cover the pipeline. Model weights, source concept art and the selected backend have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The record tools and locally run scripts need their own environment. Generation can require hosted credits or compatible local hardware, depending on the chosen route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source 2](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)

### Limitations

Review surfaces that a reference view cannot see. Documentation notes historical package breakage. Target a documented compatible version and verify the chosen feature set. [Source 1](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md) [Source 2](https://mcp-tool-shop-org.github.io/facet/handbook/getting-started/)

### Get the tool

- [Repository](https://github.com/mcp-tool-shop-org/facet)
- [Documentation](https://github.com/mcp-tool-shop-org/facet/blob/main/README.md)

## VRC TransKey

WebXR, VR & AR · Accessible live captions and signed media · Accessible media & assistive creation

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Draft and translate a short message during a VRChat performance or rehearsal, with the original and translated text available for comparison.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/2952151730-svg/vrc-transkey/blob/main/LICENSE)
- **Creative results · documented:** The bilingual source documents the virtual keyboard, desktop preview, OSC handoff and multiple translation engines. The preview does not validate headset comfort, timing or multilingual accuracy. [Source](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/2952151730-svg/vrc-transkey/releases/tag/v1.3.1)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The app’s MIT grant does not cover VRChat, SteamVR, speech models, Ollama model weights or the remote translators. Host and translator availability vary. A separately hosted model can incur charges, while local translation needs suitable hardware. [Source](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)

The overlay and provider choices depend on host compatibility. Review a generated translation before sending it to other participants. Source and documentation review.

### How it uses AI

The SteamVR overlay routes entered or spoken text through configurable providers, including DeepSeek, Gemini and a local Ollama choice, then sends approved text to the VRChat chatbox over OSC. [Source](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)

### Introduction

The SteamVR overlay routes entered or spoken text through configurable providers, including DeepSeek, Gemini and a local Ollama choice, then sends approved text to the VRChat chatbox over OSC. [Source 1](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)

### What it is good for

Draft and translate a short message during a VRChat performance or rehearsal, with the original and translated text available for comparison. [Source 1](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)

### Demo & examples

The bilingual source documents the virtual keyboard, desktop preview, OSC handoff and multiple translation engines. The preview does not validate headset comfort, timing or multilingual accuracy. [Source 1](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)

1. Obtain the documented Windows release or create the Python environment with PyQt6, OpenVR and OSC packages.
2. Enable OSC in the supported VRChat setup and start SteamVR for the overlay path.
3. Choose the local model route or configure a permitted remote translation service.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)

1. Try the desktop preview with a short stage announcement and compare source and target text.
2. In a local rehearsal, enable the overlay and test an intentional chatbox send.
3. Inspect for dropped input or delay before using it during a performance.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)

- **Hardware:** The docs do not give a universal VR device or VRAM floor. Running a local Ollama model has separate compute and storage needs.
- **Software:** Windows executable or Python plus PyQt6, PyOpenGL, OpenVR, python-osc and requests. SteamVR and VRChat are required for the scoped in-world path.
- **Platforms:** Windows with the documented SteamVR/VRChat route. A desktop preview is separate from a headset build. Native portable-headset support was not established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/2952151730-svg/vrc-transkey/blob/main/LICENSE) [Source 2](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)

- **Code:** MIT
- **Weights:** The app’s MIT grant does not cover VRChat, SteamVR, speech models, Ollama model weights or the remote translators.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Host and translator availability vary. A separately hosted model can incur charges, while local translation needs suitable hardware.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)

### Limitations

The overlay and provider choices depend on host compatibility. Review a generated translation before sending it to other participants. [Source 1](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/2952151730-svg/vrc-transkey)
- [Documentation](https://github.com/2952151730-svg/vrc-transkey/blob/main/README.md)

## ManimANG

Motion capture & character animation · Data art & scientific visualization · Creative learning & authoring · Node-based motion graphics and procedural handoffs

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Build a short animated explainer with editable scene code, narration and frame-by-frame layout checks.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ainewground/ManimANG/blob/main/LICENSE)
- **Creative results · documented:** The authors publish comparison renders and a Korean narration example. These provide the project’s quality claims and a starting scene, with no independent benchmark assessment. [Source](https://github.com/ainewground/ManimANG/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/ainewground/ManimANG/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/ainewground/ManimANG/releases/tag/v0.1.1-showcase)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The repository grant is separate from the particular voice model, fonts and optional provider terms. Verify narration rights and selected model distribution. Local rendering and the selected voice model require compute. Provider or OS speech routes have separate availability and costs. [Source](https://github.com/ainewground/ManimANG/blob/main/README.md)

Check mathematical and translation accuracy separately. The author’s render comparisons do not predict performance for complex scenes or every device. Source and documentation review.

### How it uses AI

The renderer includes an agent workflow that can inspect 3D scene placement and use a model to iterate on layout, with an optional local QwenTTS route for narration. Code and renders remain editable. [Source](https://github.com/ainewground/ManimANG/blob/main/README.md)

### Introduction

The renderer includes an agent workflow that can inspect 3D scene placement and use a model to iterate on layout, with an optional local QwenTTS route for narration. Code and renders remain editable. [Source 1](https://github.com/ainewground/ManimANG/blob/main/README.md)

### What it is good for

Build a short animated explainer with editable scene code, narration and frame-by-frame layout checks. [Source 1](https://github.com/ainewground/ManimANG/blob/main/README.md)

### Demo & examples

The authors publish comparison renders and a Korean narration example. These provide the project’s quality claims and a starting scene, with no independent benchmark assessment. [Source 1](https://github.com/ainewground/ManimANG/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/ainewground/ManimANG/blob/main/README.md)

1. Install the documented manimgx package into a Python 3.13+ environment for the native route.
2. Verify the packaged engine and renderer on a short sample. Configure the MLX QwenTTS voice only on its documented Apple Silicon path.
3. Use the browser route separately if needed, with its own WebGPU and Pyodide requirements.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/ainewground/ManimANG/blob/main/README.md)

1. Adapt the source’s short mathematical scene and add one narrated line.
2. Render and inspect text, occlusion and captions in a first preview.
3. Fix the timing or layout in the source scene before the final export.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/ainewground/ManimANG/blob/main/README.md)

- **Hardware:** Native rendering uses wgpu. The author’s timing numbers apply to specific hardware, and no universal GPU, VRAM or memory minimum was established.
- **Software:** Python 3.13+ and the manimgx distribution. Browser mode uses a separate npm path. The optional local voice uses Apple Silicon MLX.
- **Platforms:** The upstream installation lists macOS, Linux and Windows for the native package plus a WebGPU browser build. Voice and accelerator parity is not implied.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/ainewground/ManimANG/blob/main/LICENSE) [Source 2](https://github.com/ainewground/ManimANG/blob/main/README.md)

- **Code:** MIT
- **Weights:** The repository grant is separate from the particular voice model, fonts and optional provider terms. Verify narration rights and selected model distribution.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local rendering and the selected voice model require compute. Provider or OS speech routes have separate availability and costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/ainewground/ManimANG/blob/main/README.md)

### Limitations

Check mathematical and translation accuracy separately. The author’s render comparisons do not predict performance for complex scenes or every device. [Source 1](https://github.com/ainewground/ManimANG/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/ainewground/ManimANG)
- [Documentation](https://github.com/ainewground/ManimANG/blob/main/README.md)

## AetherCanvas AI

Images & design · Browser tools & web media · VFX, compositing & relighting · Editing, captions & post-production

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Edit a localized region of a product or portrait image in a browser UI backed by a local ComfyUI model.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/LICENSE)
- **Creative results · documented:** The source provides illustrations, a model-manager example and sample processing times from its own GPU. Some optional video modes add distinct checkpoints and runtimes. [Source](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT app code does not confer rights to Qwen-Image, Wan or optional enhancement models. Select and check the actual weights rather than assuming a common license. Local inference incurs GPU, disk and download costs. The scoped editing path does not need a paid provider API. [Source](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)

Low-VRAM settings constrain speed and supported routes. Preview masks and exact unedited pixels yourself, especially if image archival fidelity matters. Source and documentation review.

### How it uses AI

The app wraps ComfyUI workflows for image generation, inpainting and expansion. Its model choice and workflow determine whether original pixels outside the edited area are retained. [Source](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)

### Introduction

The app wraps ComfyUI workflows for image generation, inpainting and expansion. Its model choice and workflow determine whether original pixels outside the edited area are retained. [Source 1](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)

### What it is good for

Edit a localized region of a product or portrait image in a browser UI backed by a local ComfyUI model. [Source 1](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)

### Demo & examples

The source provides illustrations, a model-manager example and sample processing times from its own GPU. Some optional video modes add distinct checkpoints and runtimes. [Source 1](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)

1. Prepare the documented local ComfyUI and Python/Flask environment.
2. Fetch the model files for the selected editing workflow and configure the supplied model-path template.
3. Start ComfyUI and the local UI, confirming the chosen model is visible before editing.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)

1. Open one image, paint a small mask and request a concrete edit.
2. Compare the edge and unmasked region against the reference.
3. Save the result and record the checkpoint and settings before moving to a larger input.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)

- **Hardware:** The maintainer documents an NVIDIA 6 GB VRAM example, an RTX 2060 test system and higher page-file requirements on Windows. Model size and setup vary by route.
- **Software:** Flask browser server, ComfyUI, selected checkpoint and matching dependencies. Optional tools such as Ollama prompt rewriting are separate.
- **Platforms:** A Windows path and local browser connection are documented. A browser interface alone does not establish local compute support on all OSes.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/LICENSE) [Source 2](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)

- **Code:** MIT
- **Weights:** The MIT app code does not confer rights to Qwen-Image, Wan or optional enhancement models. Select and check the actual weights rather than assuming a common license.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local inference incurs GPU, disk and download costs. The scoped editing path does not need a paid provider API.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)

### Limitations

Low-VRAM settings constrain speed and supported routes. Preview masks and exact unedited pixels yourself, especially if image archival fidelity matters. [Source 1](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/CursedPrograms/AetherCanvas-AI)
- [Documentation](https://github.com/CursedPrograms/AetherCanvas-AI/blob/main/README.md)

## AbstractsMV

Typography, fonts & layout · Audio, music & voice · Video, animation & film · Node-based motion graphics and procedural handoffs

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Make a timed lyric video that stays editable at the song, lyric and style-pack level.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/zallxz/AbstractsMV/blob/main/LICENSE)
- **Creative results · documented:** The Indonesian documentation describes an included demo and storyboard preview. It provides lyric timing and vertical export routes. Alignment accuracy remains dependent on recording quality and pronunciation. [Source](https://github.com/zallxz/AbstractsMV/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/zallxz/AbstractsMV/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The software grant is separate from Whisper checkpoints, optional model providers, fonts and music rights. Local alignment and rendering have compute and model download costs. Optional assistant planning has separately configured account terms. [Source](https://github.com/zallxz/AbstractsMV/blob/main/README.md)

Review lyrics at word boundaries and compare render examples with your sequence. The workflow does not supply rights to music or generated fonts. Source and documentation review.

### How it uses AI

The project uses faster-whisper for word-level transcription/alignment, combines musical timings with a browser visual engine, and supplies optional model-driven planning alongside explicit project data. [Source](https://github.com/zallxz/AbstractsMV/blob/main/README.md)

### Introduction

The project uses faster-whisper for word-level transcription/alignment, combines musical timings with a browser visual engine, and supplies optional model-driven planning alongside explicit project data. [Source 1](https://github.com/zallxz/AbstractsMV/blob/main/README.md)

### What it is good for

Make a timed lyric video that stays editable at the song, lyric and style-pack level. [Source 1](https://github.com/zallxz/AbstractsMV/blob/main/README.md)

### Demo & examples

The Indonesian documentation describes an included demo and storyboard preview. It provides lyric timing and vertical export routes. Alignment accuracy remains dependent on recording quality and pronunciation. [Source 1](https://github.com/zallxz/AbstractsMV/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/zallxz/AbstractsMV/blob/main/README.md)

1. For the analytical/render route set up Node dependencies, Playwright Chromium, Python dependencies and ffmpeg.
2. Start the optional local web editor through an HTTP server. Load the supplied example before using your own audio.
3. Choose the needed alignment language and document the selected rendering path.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/zallxz/AbstractsMV/blob/main/README.md)

1. Prepare a rights-cleared song and its lyric text.
2. Generate and check timed lyrics, then choose a style pack and preview a storyboard.
3. Review legibility and synchronization, and render a short sample before exporting the complete video.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/zallxz/AbstractsMV/blob/main/README.md)

- **Hardware:** No universal CPU, RAM or VRAM floor is stated for speech alignment and render. Resource usage depends on duration, model and output resolution.
- **Software:** Node, Chromium via Playwright, Python with librosa and faster-whisper and ffmpeg in the CLI path. Browser ES modules require an HTTP-served UI.
- **Platforms:** Local command-line render and browser authoring are documented. OS, browser and hardware support beyond dependencies were not independently verified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/zallxz/AbstractsMV/blob/main/LICENSE) [Source 2](https://github.com/zallxz/AbstractsMV/blob/main/README.md)

- **Code:** MIT
- **Weights:** The software grant is separate from Whisper checkpoints, optional model providers, fonts and music rights.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local alignment and rendering have compute and model download costs. Optional assistant planning has separately configured account terms.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/zallxz/AbstractsMV/blob/main/README.md)

### Limitations

Review lyrics at word boundaries and compare render examples with your sequence. The workflow does not supply rights to music or generated fonts. [Source 1](https://github.com/zallxz/AbstractsMV/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/zallxz/AbstractsMV)
- [Documentation](https://github.com/zallxz/AbstractsMV/blob/main/README.md)

## Mosaic Mask

Video, animation & film · Interactive, immersive & live media · Avatars, digital humans & lip sync · VFX, compositing & relighting

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Apply a shifting, tracked mosaic as a live video effect, and record an example for a gallery or stream.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/LICENSE)
- **Creative results · documented:** The author supplies a short mosaic clip and samples at multiple moments showing the effect. They document tracked occlusion controls and virtual-camera or recording paths. [Source](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/CursedPrograms/Mosaic-Mask/releases/tag/v2.0.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Code, face assets, face-mesh weights and optional trained voices have separate terms. Verify the actual assets before reuse or distribution. The scoped code path runs locally and uses device compute. OBS virtual camera, optional cable and audio tools have their own distribution and operating terms. [Source](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)

Treat this as a visual effect. Retain consent and check output behavior at frame edges, occlusions and tracking loss before sharing. Source and documentation review.

### How it uses AI

The native route uses YuNet and MediaPipe Face Mesh through ONNX Runtime to track a face. The compositor changes patches from a set of synthetic faces while preserving its tracking. Separate optional voice routes differ by build. [Source](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)

### Introduction

The native route uses YuNet and MediaPipe Face Mesh through ONNX Runtime to track a face. The compositor changes patches from a set of synthetic faces while preserving its tracking. Separate optional voice routes differ by build. [Source 1](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)

### What it is good for

Apply a shifting, tracked mosaic as a live video effect, and record an example for a gallery or stream. [Source 1](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)

### Demo & examples

The author supplies a short mosaic clip and samples at multiple moments showing the effect. They document tracked occlusion controls and virtual-camera or recording paths. [Source 1](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)

1. Choose the documented Windows C++ build or the Windows/Linux Python route.
2. Review the installer or launcher and configure the virtual camera only for the local session.
3. Use the sample synthetic face assets or a rights-cleared face set.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)

1. Preview a short recording with real movement and test hand occlusion.
2. Inspect which regions the effect actually covers while turning or moving out of frame.
3. Only then select the OBS virtual camera for a private rehearsal or save the local result.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)

- **Hardware:** The author lists 4 GB RAM and a webcam, roughly 250 MB for the native route or 1 GB for Python, and a 64-bit CPU. OpenGL 3.3 is specified for the native window. Performance is workload-specific.
- **Software:** Native version uses ONNX, OpenCV and OBS Virtual Camera in the documented path. The Python variant sets up Python 3.11, MediaPipe, OpenCV and pyvirtualcam. Audio/recording adds optional dependencies.
- **Platforms:** Windows 10/11 x64 for both documented variants, Linux for the Python route. Other platform and virtual-camera compatibility needs checking.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/LICENSE) [Source 2](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)

- **Code:** MIT
- **Weights:** Code, face assets, face-mesh weights and optional trained voices have separate terms. Verify the actual assets before reuse or distribution.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The scoped code path runs locally and uses device compute. OBS virtual camera, optional cable and audio tools have their own distribution and operating terms.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)

### Limitations

Treat this as a visual effect. Retain consent and check output behavior at frame edges, occlusions and tracking loss before sharing. [Source 1](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/CursedPrograms/Mosaic-Mask)
- [Documentation](https://github.com/CursedPrograms/Mosaic-Mask/blob/main/README.md)

## Sketch2Style ControlNet Fashion

Fashion, textiles & wearable media · Fabric, garment and sewing-pattern generation · Images & design

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Explore color and styling variations from a sketch while comparing the shape against its sketch reference.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/LICENSE)
- **Creative results · documented:** The project presents images, metrics and a comparison table for its class-project experiments. The dataset and baseline define what those results measure. The review did not validate them on production apparel. [Source](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The Apache software grant does not establish rights for Stable Diffusion, ControlNet checkpoint variants, dataset images or design references. Local inference and optional training consume compute and storage. Model downloads depend on availability and terms. [Source](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)

The source is a sketch-to-image study. Evaluate silhouette retention and avoid treating an illustration or reported similarity metric as pattern accuracy. Source and documentation review.

### How it uses AI

The released notebook and inference examples use Stable Diffusion and ControlNet to condition generated fashion images on sketch structure. The authors compare additional fine-tuned variants. [Source](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)

### Introduction

The released notebook and inference examples use Stable Diffusion and ControlNet to condition generated fashion images on sketch structure. The authors compare additional fine-tuned variants. [Source 1](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)

### What it is good for

Explore color and styling variations from a sketch while comparing the shape against its sketch reference. [Source 1](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)

### Demo & examples

The project presents images, metrics and a comparison table for its class-project experiments. The dataset and baseline define what those results measure. The review did not validate them on production apparel. [Source 1](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)

1. Create the documented Python environment and inspect the pinned diffusion, Transformers and Hub dependencies.
2. Choose the source’s compatible PyTorch and CUDA path, and verify availability and terms of the selected checkpoint.
3. Use the documented pretrained pipeline before considering the separate training workflow.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)

1. Choose a simple owned sketch and specify a visual style in a prompt.
2. Generate a few controlled options and compare seam and silhouette placement visually.
3. Save a study and keep it separate from a fitted pattern or manufacturing document.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)

- **Hardware:** The source recommends CUDA 12.8+ with PyTorch 2.10+. A universal VRAM, RAM or disk requirement was not measured in the reviewed docs.
- **Software:** Python 3.12+, PyTorch and the documented pinned diffusers 0.21.4, Transformers 4.30.2 and huggingface-hub 0.19.4. Each dependency combination needs validation before use.
- **Platforms:** The reference Python/CUDA route is documented. Native standalone packages and non-CUDA acceleration were not established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/LICENSE) [Source 2](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** The Apache software grant does not establish rights for Stable Diffusion, ControlNet checkpoint variants, dataset images or design references.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local inference and optional training consume compute and storage. Model downloads depend on availability and terms.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)

### Limitations

The source is a sketch-to-image study. Evaluate silhouette retention and avoid treating an illustration or reported similarity metric as pattern accuracy. [Source 1](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion)
- [Documentation](https://github.com/AI688-Final-Project-Spring-2026/Sketch2Style-ControlNet-Fashion/blob/main/README.md)

## Natif

Mobile, edge & on-device creation · Browser tools & web media · Audio, music & voice · Emerging & cross-disciplinary creative AI

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype local transcription or model-assisted asset annotation in a browser or mobile creative interface.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read all nine Apache 2.0 sections including conditions, patent rights and limitations. The application appendix substitutes the project copyright notice. This grant does not cover all endpoint models. [Source](https://github.com/adanzweig/natif/blob/main/LICENSE)
- **Creative results · documented:** The project links a browser playground and shows a schema-constrained local request. This documents an integration route. It does not validate every model, target device or media file. [Source](https://github.com/adanzweig/natif/blob/main/README.md) [Source](https://benatif.com/docs/)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/adanzweig/natif/blob/main/README.md) [Source](https://benatif.com/docs/)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The Apache client SDK grant is distinct from selected model checkpoints and any hosted fallback. The scoped route runs on device once weights are available. A consented provider fallback can bring account and usage costs. [Source](https://github.com/adanzweig/natif/blob/main/README.md) [Source](https://benatif.com/docs/)

Treat automatic device/model selection as a point to test, especially with private media and less capable devices. Source and documentation review.

### How it uses AI

The SDK checks available device resources, selects compatible local inference models, downloads and caches weights, and validates structured outputs. Its cloud path is documented as consent-gated. [Source](https://github.com/adanzweig/natif/blob/main/README.md) [Source](https://benatif.com/docs/)

### Introduction

The SDK checks available device resources, selects compatible local inference models, downloads and caches weights, and validates structured outputs. Its cloud path is documented as consent-gated. [Source 1](https://github.com/adanzweig/natif/blob/main/README.md) [Source 2](https://benatif.com/docs/)

### What it is good for

Prototype local transcription or model-assisted asset annotation in a browser or mobile creative interface. [Source 1](https://github.com/adanzweig/natif/blob/main/README.md) [Source 2](https://benatif.com/docs/)

### Demo & examples

The project links a browser playground and shows a schema-constrained local request. This documents an integration route. It does not validate every model, target device or media file. [Source 1](https://github.com/adanzweig/natif/blob/main/README.md) [Source 2](https://benatif.com/docs/)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/adanzweig/natif/blob/main/README.md) [Source 2](https://benatif.com/docs/)

1. Choose the web package to test the documented browser route first.
2. Use the project’s device/model support instructions and disable cloud fallback for a local proof of concept.
3. Choose a media task and download the supported weights for the device.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/adanzweig/natif/blob/main/README.md) [Source 2](https://benatif.com/docs/)

1. Test with a short sample in an appropriate integration.
2. Inspect the returned structured transcript or labels before using them to name assets.
3. Exercise the device-unavailable state and record whether fallback is disabled.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/adanzweig/natif/blob/main/README.md) [Source 2](https://benatif.com/docs/)

- **Hardware:** Capability checks consider available device memory and free storage. The chosen model determines the actual footprint and acceleration path.
- **Software:** The documented web SDK uses JavaScript and capability-dependent WebGPU. Native stack and media inputs depend on the selected package.
- **Platforms:** The sources list Web, React Native and other native packages with different capabilities. A working web example does not guarantee platform parity.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/adanzweig/natif/blob/main/LICENSE) [Source 2](https://github.com/adanzweig/natif/blob/main/README.md) [Source 3](https://benatif.com/docs/)

- **Code:** Apache-2.0
- **Weights:** The Apache client SDK grant is distinct from selected model checkpoints and any hosted fallback.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The scoped route runs on device once weights are available. A consented provider fallback can bring account and usage costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/adanzweig/natif/blob/main/README.md) [Source 2](https://benatif.com/docs/)

### Limitations

Treat automatic device/model selection as a point to test, especially with private media and less capable devices. [Source 1](https://github.com/adanzweig/natif/blob/main/README.md) [Source 2](https://benatif.com/docs/)

### Get the tool

- [Repository](https://github.com/adanzweig/natif)
- [Documentation](https://github.com/adanzweig/natif/blob/main/README.md)

## Aimake Creator

Creative publishing & presentation · Typography, fonts & layout · Images & design · Storyboarding, narrative & comics

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Turn a source-checked brief into editable slides, a social carousel and an export package with a single workspace.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/chicogong/aimake-creator/blob/main/LICENSE)
- **Creative results · documented:** The authors publish a four-card example and a desk-lighting creator kit, with a storyboard and cover route. The source separates local publishing bundles from verified platform drafts. [Source](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source](https://aimake.cc/playground/)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source](https://aimake.cc/playground/)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/chicogong/aimake-creator/releases/tag/v2.0.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT covers the tool. Layouts, fonts, supplied source images and opted-in agents/models may carry different rights. Bundled examples and local exports do not require model calls. Configured AI providers and publication accounts can have charges and access requirements. [Source](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source](https://aimake.cc/playground/)

Confirm citation accuracy and output layout after revisions. A local publishing bundle does not itself prove successful publication. Source and documentation review.

### How it uses AI

The tool keeps source notes, briefs, deck and article assets in a workspace and can use a configured model or agent for distillation and editing. The documented renderers deliver production formats from the retained project files. [Source](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source](https://aimake.cc/playground/)

### Introduction

The tool keeps source notes, briefs, deck and article assets in a workspace and can use a configured model or agent for distillation and editing. The documented renderers deliver production formats from the retained project files. [Source 1](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source 2](https://aimake.cc/playground/)

### What it is good for

Turn a source-checked brief into editable slides, a social carousel and an export package with a single workspace. [Source 1](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source 2](https://aimake.cc/playground/)

### Demo & examples

The authors publish a four-card example and a desk-lighting creator kit, with a storyboard and cover route. The source separates local publishing bundles from verified platform drafts. [Source 1](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source 2](https://aimake.cc/playground/)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source 2](https://aimake.cc/playground/)

1. Use the official macOS desktop installer or the Node CLI with Node.js 22 or newer.
2. Open the bundled demo in a workspace and verify a local render path.
3. Configure a permitted provider or local agent only for the optional AI editing stage.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source 2](https://aimake.cc/playground/)

1. Start with a short source note and distill a brief.
2. Check every statement against its source before generating slide text. Edit the stage or Markdown directly.
3. Export a small editable PPTX or image carousel and compare the outputs with the workspace.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source 2](https://aimake.cc/playground/)

- **Hardware:** Source docs do not publish a universal RAM or GPU minimum. The chosen browser renderer, output resolution and model path determine workload.
- **Software:** Node.js 22+, CLI or desktop app. PNG/PDF use Playwright Chromium, while MP4 export also requires FFmpeg. The model endpoint is configured separately.
- **Platforms:** Native macOS and a Node CLI are documented. Installability on other CLI-capable systems requires dependency verification. No native Windows app is claimed.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/chicogong/aimake-creator/blob/main/LICENSE) [Source 2](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source 3](https://aimake.cc/playground/)

- **Code:** MIT
- **Weights:** MIT covers the tool. Layouts, fonts, supplied source images and opted-in agents/models may carry different rights.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Bundled examples and local exports do not require model calls. Configured AI providers and publication accounts can have charges and access requirements.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source 2](https://aimake.cc/playground/)

### Limitations

Confirm citation accuracy and output layout after revisions. A local publishing bundle does not itself prove successful publication. [Source 1](https://github.com/chicogong/aimake-creator/blob/main/README.md) [Source 2](https://aimake.cc/playground/)

### Get the tool

- [Repository](https://github.com/chicogong/aimake-creator)
- [Documentation](https://github.com/chicogong/aimake-creator/blob/main/README.md)

## Li Talk Skills

Creative publishing & presentation · Typography, fonts & layout · Creative learning & authoring · Storyboarding, narrative & comics

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Draft and rehearse an editable Chinese-language or multilingual browser slide presentation.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/xiaoli1999/li-talk-skills/blob/master/LICENSE)
- **Creative results · documented:** The author’s tour describes editing, speaker notes and presentation pacing, with multiple visual styles. Model quality and final layout are distinct from the offline playback code. [Source](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source](https://xiaoli1999.github.io/li-talk-skills/tour/)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source](https://xiaoli1999.github.io/li-talk-skills/tour/)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The Apache software grant does not expand a model host’s terms or rights for supplied visual assets and fonts. Playback can be offline. Model-assisted writing and edits depend on the selected local or hosted agent account and compute. [Source](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source](https://xiaoli1999.github.io/li-talk-skills/tour/)

The source states that HTML presentation and rehearsal are the intended output. PPTX or PDF export is outside this documented workflow. Source and documentation review.

### How it uses AI

The project connects a supported coding/model agent to a structured workflow for outline, speaker script, style, first slides and reviewer approval. The generated project is plain browser HTML with an edit mode. [Source](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source](https://xiaoli1999.github.io/li-talk-skills/tour/)

### Introduction

The project connects a supported coding/model agent to a structured workflow for outline, speaker script, style, first slides and reviewer approval. The generated project is plain browser HTML with an edit mode. [Source 1](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source 2](https://xiaoli1999.github.io/li-talk-skills/tour/)

### What it is good for

Draft and rehearse an editable Chinese-language or multilingual browser slide presentation. [Source 1](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source 2](https://xiaoli1999.github.io/li-talk-skills/tour/)

### Demo & examples

The author’s tour describes editing, speaker notes and presentation pacing, with multiple visual styles. Model quality and final layout are distinct from the offline playback code. [Source 1](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source 2](https://xiaoli1999.github.io/li-talk-skills/tour/)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source 2](https://xiaoli1999.github.io/li-talk-skills/tour/)

1. Review the repository and its documented agent install path, which uses Node.js 18 or newer.
2. Select a compatible model host with local file access and confirm the project settings.
3. Open the publisher’s browser tour to inspect the editable presentation route.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source 2](https://xiaoli1999.github.io/li-talk-skills/tour/)

1. Give the agent your topic and source notes, then review outline and script before generating more slides.
2. Approve a short style sample and use browser editing to adjust placement and pacing.
3. Rehearse the saved HTML locally and inspect target screens before presenting.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source 2](https://xiaoli1999.github.io/li-talk-skills/tour/)

- **Hardware:** No model hardware minimum is stated. The result is an offline HTML playback route in the publisher’s docs.
- **Software:** Node.js 18+ for documented skill setup, a compatible model/agent host for creation and a browser for the generated presentation.
- **Platforms:** The documented playback is browser-based on desktop and mobile layouts. The selected agent governs authoring platform support.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/xiaoli1999/li-talk-skills/blob/master/LICENSE) [Source 2](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source 3](https://xiaoli1999.github.io/li-talk-skills/tour/)

- **Code:** Apache-2.0
- **Weights:** The Apache software grant does not expand a model host’s terms or rights for supplied visual assets and fonts.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Playback can be offline. Model-assisted writing and edits depend on the selected local or hosted agent account and compute.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source 2](https://xiaoli1999.github.io/li-talk-skills/tour/)

### Limitations

The source states that HTML presentation and rehearsal are the intended output. PPTX or PDF export is outside this documented workflow. [Source 1](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md) [Source 2](https://xiaoli1999.github.io/li-talk-skills/tour/)

### Get the tool

- [Repository](https://github.com/xiaoli1999/li-talk-skills)
- [Documentation](https://github.com/xiaoli1999/li-talk-skills/blob/master/README.md)

## Everything Studio

Emerging & cross-disciplinary creative AI · Images & design · Audio, music & voice · Browser tools & web media · 3D, reconstruction & assets

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Try a locally hosted project workspace where each creative experiment has editable project files and an explicit agent backend.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read the full GPLv3 document against the complete publisher version. Markdown headings and links change the rendering, with operative share, source and liability conditions retained. [Source](https://github.com/bugfishtm/ai-everything/blob/main/LICENSE.md)
- **Creative results · documented:** The maintainer shows the browser DAW and 3D editor interface and documents supported exports. These describe an integration workflow without evaluating the quality of model-generated assets. [Source](https://github.com/bugfishtm/ai-everything/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/bugfishtm/ai-everything/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/bugfishtm/ai-everything/releases/tag/1.5)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** GNU GPL grant covers the project code. Each AI account, downstream tools, media and generated assets have separate terms. Local hosting consumes compute and disk. Each user supplies a selected model subscription, key or supported local route. [Source](https://github.com/bugfishtm/ai-everything/blob/main/README.md)

Check the material handled by the chosen model and use an isolated test project. The source documents multiple connected tools with different dependencies and access requirements. Source and documentation review.

### How it uses AI

The studio connects a user-authorized model agent to creative projects with explicit editable data: a song’s arrangement is stored as text and a 3D scene can be edited in the built-in editor and exported. The app orchestrates a selected account and commits revisions. [Source](https://github.com/bugfishtm/ai-everything/blob/main/README.md)

### Introduction

The studio connects a user-authorized model agent to creative projects with explicit editable data: a song’s arrangement is stored as text and a 3D scene can be edited in the built-in editor and exported. The app orchestrates a selected account and commits revisions. [Source 1](https://github.com/bugfishtm/ai-everything/blob/main/README.md)

### What it is good for

Try a locally hosted project workspace where each creative experiment has editable project files and an explicit agent backend. [Source 1](https://github.com/bugfishtm/ai-everything/blob/main/README.md)

### Demo & examples

The maintainer shows the browser DAW and 3D editor interface and documents supported exports. These describe an integration workflow without evaluating the quality of model-generated assets. [Source 1](https://github.com/bugfishtm/ai-everything/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/bugfishtm/ai-everything/blob/main/README.md)

1. Review the project’s documented x86-64 Docker and Compose setup.
2. Start the workspace privately, configure an authorized model route and check project storage.
3. Choose a single media studio instead of enabling unrelated integrations.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/bugfishtm/ai-everything/blob/main/README.md)

1. Create a throwaway song or scene project and ask for a small change.
2. Review the proposed project file and preview the result before keeping it.
3. Export a single artifact and validate the asset separately from the agent’s claimed result.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/bugfishtm/ai-everything/blob/main/README.md)

- **Hardware:** The maintainer lists x86-64, minimum 4 GB RAM (8 GB recommended) and roughly 15 GB disk for the documented server route. Model workloads can require other compute.
- **Software:** Docker Compose v2, current browser and an authorized model account for the AI layer. Agent selection and renderer dependencies vary by studio.
- **Platforms:** Self-hosted x86-64 server with current supported browser clients. Target-device parity does not follow from having a browser interface.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/bugfishtm/ai-everything/blob/main/LICENSE.md) [Source 2](https://github.com/bugfishtm/ai-everything/blob/main/README.md)

- **Code:** GPL-3.0
- **Weights:** GNU GPL grant covers the project code. Each AI account, downstream tools, media and generated assets have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local hosting consumes compute and disk. Each user supplies a selected model subscription, key or supported local route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/bugfishtm/ai-everything/blob/main/README.md)

### Limitations

Check the material handled by the chosen model and use an isolated test project. The source documents multiple connected tools with different dependencies and access requirements. [Source 1](https://github.com/bugfishtm/ai-everything/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/bugfishtm/ai-everything)
- [Documentation](https://github.com/bugfishtm/ai-everything/blob/main/README.md)

## Qwen3 Subtitle Workflow

Editing, captions & post-production · Accessible live captions and signed media · Mobile, edge & on-device creation

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prepare a hand-checked Chinese spoken-word transcript and align it to an editable SRT on Apple Silicon.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/LICENSE)
- **Creative results · documented:** The maintainer documents outputs at each stage, including machine transcript, timed metadata, alignment and validation logs. The sample is a reproducibility path, not independent caption accuracy evidence. [Source](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Selected weights are the linked MLX Qwen3-ASR-0.6B-6bit and Qwen3-ForcedAligner-0.6B. Their Hub model terms are separate from the code grant. The inference path runs locally after model downloads. Optional agent editing can transmit the transcript into that host’s context and has separate account terms. [Source](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

Long segments have additional timing metadata requirements. Confirm punctuation, names, silence and cue boundaries before distributing captions. Source and documentation review.

### How it uses AI

The command-line path uses local MLX Qwen3-ASR for transcription and Qwen3 ForcedAligner for timing. Optional agent proofreading and segmentation is separate from the model-generated timecodes and local validation. [Source](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

### Introduction

The command-line path uses local MLX Qwen3-ASR for transcription and Qwen3 ForcedAligner for timing. Optional agent proofreading and segmentation is separate from the model-generated timecodes and local validation. [Source 1](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source 2](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source 3](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

### What it is good for

Prepare a hand-checked Chinese spoken-word transcript and align it to an editable SRT on Apple Silicon. [Source 1](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source 2](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source 3](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

### Demo & examples

The maintainer documents outputs at each stage, including machine transcript, timed metadata, alignment and validation logs. The sample is a reproducibility path, not independent caption accuracy evidence. [Source 1](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source 2](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source 3](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source 2](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source 3](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

1. Install the documented uv and FFmpeg prerequisites on Apple Silicon macOS 15+.
2. Review and follow the repository setup for its adjacent Python/model environments.
3. Prepare the exact ASR and aligner checkpoints listed in the source.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source 2](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source 3](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

1. Extract a short, rights-cleared Mandarin audio sample and transcribe it.
2. Correct words and punctuation in a separate transcript, then use the documented forced alignment and validation.
3. Inspect differences and audition the final SRT, especially longer clips and speaker boundaries.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source 2](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source 3](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

- **Hardware:** Apple Silicon and Metal access are documented prerequisites. The reviewed material gives no universal RAM or storage minimum.
- **Software:** macOS 15+, uv, FFmpeg with ffprobe and the documented Python 3.12/MLX runtime. Agent proofreading is optional and depends on the selected host.
- **Platforms:** The profile covers Apple Silicon macOS. The local runtime and independent terminal workflow are documented. Other platforms are not inferred.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/LICENSE) [Source 2](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source 3](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source 4](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

- **Code:** MIT
- **Weights:** Selected weights are the linked MLX Qwen3-ASR-0.6B-6bit and Qwen3-ForcedAligner-0.6B. Their Hub model terms are separate from the code grant.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The inference path runs locally after model downloads. Optional agent editing can transmit the transcript into that host’s context and has separate account terms.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source 2](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source 3](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

### Limitations

Long segments have additional timing metadata requirements. Confirm punctuation, names, silence and cue boundaries before distributing captions. [Source 1](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md) [Source 2](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-6bit) [Source 3](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)

### Get the tool

- [Repository](https://github.com/kingabird/qwen3-subtitle-workflow)
- [Documentation](https://github.com/kingabird/qwen3-subtitle-workflow/blob/main/README.md)

## Photo Restore

Photography, restoration & color · Neural film scan, color and reflection recovery · Images & design

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Try a Windows CPU workflow for restoring a scanned print, with original pixels available for comparison.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/sasxdj-cmyk/photo-restore/blob/main/LICENSE)
- **Creative results · documented:** The first-party README describes image restoration stages and packaged assets. Preview and inspect a representative image. No independent repeatability evaluation was obtained. [Source](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/sasxdj-cmyk/photo-restore/releases/tag/v0.2.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT app grant is distinct from each bundled ONNX checkpoint and related redistribution notices. Review the actual release content before reuse. The scoped app processes locally. Model assets are described as bundled in the Windows distribution, with local compute and storage costs. [Source](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)

Different restoration stages can alter fine texture or faces. Check each enabled stage separately and do not infer identical results for all platform builds. Source and documentation review.

### How it uses AI

Tauri desktop tools combine geometric crop/correction with bundled ONNX models for restoration stages. The neural paths include restoration components separate from the deterministic crop step. [Source](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)

### Introduction

Tauri desktop tools combine geometric crop/correction with bundled ONNX models for restoration stages. The neural paths include restoration components separate from the deterministic crop step. [Source 1](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)

### What it is good for

Try a Windows CPU workflow for restoring a scanned print, with original pixels available for comparison. [Source 1](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)

### Demo & examples

The first-party README describes image restoration stages and packaged assets. Preview and inspect a representative image. No independent repeatability evaluation was obtained. [Source 1](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)

1. Choose the documented x64 installer or portable package from the first-party release list.
2. Check WebView2 availability for the target Windows setup.
3. Use a copy of a damaged print for a first model comparison after reviewing the bundled model terms.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)

1. Load one scan, isolate its crop and apply just one model-assisted stage at first.
2. Compare repaired and untouched areas at full size and keep an original copy.
3. Export the reviewed result without assuming all filters preserve identity or texture.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)

- **Hardware:** The source lists a CPU-only packaged route. Installer and portable downloads are roughly 726 MiB and 750 MiB respectively. A minimum RAM figure was not verified.
- **Software:** Windows x64, WebView2, and bundled ONNX runtime and model assets. Source-build toolchains on other OSes have separate prerequisites.
- **Platforms:** Windows x64 packages are documented. Linux and macOS have source-build instructions. Their binary and runtime parity are unverified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/sasxdj-cmyk/photo-restore/blob/main/LICENSE) [Source 2](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)

- **Code:** MIT
- **Weights:** The MIT app grant is distinct from each bundled ONNX checkpoint and related redistribution notices. Review the actual release content before reuse.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The scoped app processes locally. Model assets are described as bundled in the Windows distribution, with local compute and storage costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)

### Limitations

Different restoration stages can alter fine texture or faces. Check each enabled stage separately and do not infer identical results for all platform builds. [Source 1](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/sasxdj-cmyk/photo-restore)
- [Documentation](https://github.com/sasxdj-cmyk/photo-restore/blob/main/README.md)

## Depth Loom

3D, reconstruction & assets · WebXR, VR & AR · Browser tools & web media · Photography, restoration & color

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Give a photograph subtle parallax for a web illustration and export a short silent loop.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/taokouzi5-lab/depth-loom/blob/main/LICENSE)
- **Creative results · documented:** The author provides a live demo, built-in CC0 samples and controls for original, depth and 3D views. These facilitate comparison without using personal footage. [Source](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source](https://taokouzi5-lab.github.io/depth-loom/) [Source](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source](https://taokouzi5-lab.github.io/depth-loom/) [Source](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT app code, Depth Anything V2 Small and LaMa ONNX are separately licensed artifacts. The example image credits identify CC0 samples. Model files come from the origin and the app processes locally. Storage, GPU/CPU and network transfer are device costs. [Source](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source](https://taokouzi5-lab.github.io/depth-loom/) [Source](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

This is limited-view parallax. Inspect depth discontinuities and newly filled pixels, particularly with transparent surfaces or protruding fine detail. Source and documentation review.

### How it uses AI

Depth Anything V2 Small estimates depth locally in a worker. The page builds a renderable foreground and depth-displaced background, with a LaMa fill option behind occluded areas. [Source](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source](https://taokouzi5-lab.github.io/depth-loom/) [Source](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

### Introduction

Depth Anything V2 Small estimates depth locally in a worker. The page builds a renderable foreground and depth-displaced background, with a LaMa fill option behind occluded areas. [Source 1](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source 2](https://taokouzi5-lab.github.io/depth-loom/) [Source 3](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

### What it is good for

Give a photograph subtle parallax for a web illustration and export a short silent loop. [Source 1](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source 2](https://taokouzi5-lab.github.io/depth-loom/) [Source 3](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

### Demo & examples

The author provides a live demo, built-in CC0 samples and controls for original, depth and 3D views. These facilitate comparison without using personal footage. [Source 1](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source 2](https://taokouzi5-lab.github.io/depth-loom/) [Source 3](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source 2](https://taokouzi5-lab.github.io/depth-loom/) [Source 3](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

1. Open the official deployment in a supported browser, or use the Node source build documented by the maintainer.
2. Allow the origin-served model files to load and inspect the WebGPU or WASM mode indicator.
3. Begin with a supplied sample.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source 2](https://taokouzi5-lab.github.io/depth-loom/) [Source 3](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

1. Drop a rights-cleared still, then compare the grayscale depth and parallax view.
2. Adjust depth strength and inspect edges that were hidden by the foreground.
3. Export a view PNG or a three-second silent WebM loop and inspect playback.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source 2](https://taokouzi5-lab.github.io/depth-loom/) [Source 3](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

- **Hardware:** WebGPU is preferred with a documented WASM fallback. The project documents a 20 MB input and a 1024 px processing edge. No universal device-memory minimum was established.
- **Software:** Browser Web Worker, WebGPU or WASM, Three.js and the packaged depth model. The optional fill stage uses a separate ONNX model.
- **Platforms:** Browser workflow with author examples and desktop Chromium tests. Standalone headset and OS-native support were not established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/taokouzi5-lab/depth-loom/blob/main/LICENSE) [Source 2](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source 3](https://taokouzi5-lab.github.io/depth-loom/) [Source 4](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

- **Code:** MIT
- **Weights:** The MIT app code, Depth Anything V2 Small and LaMa ONNX are separately licensed artifacts. The example image credits identify CC0 samples.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Model files come from the origin and the app processes locally. Storage, GPU/CPU and network transfer are device costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source 2](https://taokouzi5-lab.github.io/depth-loom/) [Source 3](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

### Limitations

This is limited-view parallax. Inspect depth discontinuities and newly filled pixels, particularly with transparent surfaces or protruding fine detail. [Source 1](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md) [Source 2](https://taokouzi5-lab.github.io/depth-loom/) [Source 3](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

### Get the tool

- [Repository](https://github.com/taokouzi5-lab/depth-loom)
- [Documentation](https://github.com/taokouzi5-lab/depth-loom/blob/main/README.md)

## Snap Vanish

Video, animation & film · Motion capture & character animation · VFX, compositing & relighting · Interactive, immersive & live media

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a gesture-triggered disappear-and-return effect for a browser-based video performance.

Evidence checked: 2026-11-29. No local execution implied.

Why Experimental: The maintainer describes the extension as early-stage and explicitly says live calls have not yet been tested. https://github.com/agrim-rajput/snap-vanish/blob/main/README.md

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/agrim-rajput/snap-vanish/blob/main/LICENSE)
- **Creative results · documented:** The maintainer makes available a webcam demo and a synthetic-room compositor test. The current README says recorded and synthetic inputs were tested and live calls remain untested. [Source](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/agrim-rajput/snap-vanish/releases/tag/v1.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT app’s terms are separate from the hand model, fill checkpoint and meeting platform. Processing is advertised as local in the browser. Host service and model downloads can have separate requirements. [Source](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)

Recorded and synthetic validation does not establish live-call reliability. Review microphone behavior and the visual effect before public performance. Source and documentation review.

### How it uses AI

Hand tracking detects a snap. The compositor rebuilds a background plate from observed camera frames and can use LaMa to fill unseen regions before animating a particle dissolve. [Source](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)

### Introduction

Hand tracking detects a snap. The compositor rebuilds a background plate from observed camera frames and can use LaMa to fill unseen regions before animating a particle dissolve. [Source 1](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)

### What it is good for

Prototype a gesture-triggered disappear-and-return effect for a browser-based video performance. [Source 1](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)

### Demo & examples

The maintainer makes available a webcam demo and a synthetic-room compositor test. The current README says recorded and synthetic inputs were tested and live calls remain untested. [Source 1](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)

1. Review the extension’s manifest and documented Chrome or Edge setup.
2. Start with its local preview or a private test profile and the project’s published unpacked path.
3. Review permissions before using real meeting audio or video.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)

1. Capture a clean view of a sample background and let the compositor learn the room.
2. Trigger and reverse the dissolve, testing both gesture and toolbar control.
3. Inspect reconstructed shadows and the microphone state in a controlled rehearsal.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)

- **Hardware:** A camera and compatible browser are documented. The source does not publish a general CPU, memory or VRAM bound for the model and compositor.
- **Software:** Documented Chrome or Edge extension with browser hand tracking and a LaMa fill route. The separate Meet add-on has its own integration steps.
- **Platforms:** Current source targets web calls in Chrome or Edge. Native meeting applications and other browser hosts are not documented for this route.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/agrim-rajput/snap-vanish/blob/main/LICENSE) [Source 2](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)

- **Code:** MIT
- **Weights:** The MIT app’s terms are separate from the hand model, fill checkpoint and meeting platform.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Processing is advertised as local in the browser. Host service and model downloads can have separate requirements.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)

### Limitations

Recorded and synthetic validation does not establish live-call reliability. Review microphone behavior and the visual effect before public performance. [Source 1](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/agrim-rajput/snap-vanish)
- [Documentation](https://github.com/agrim-rajput/snap-vanish/blob/main/README.md)

## Kamite

Creative learning & authoring · Accessible media & assistive creation · Creative publishing & presentation

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Capture Japanese text from a manga or media reference for local study and dictionary lookup.

Evidence checked: 2026-11-29. No local execution implied.

Why Experimental: The current README explicitly labels Kamite alpha and documents platform features that remain planned. https://github.com/fauu/Kamite/blob/master/README.md

- **Open-source software license · verified:** Read the entire Markdown-formatted AGPLv3 document including network-use source obligations. The GNU copyright formatting and insertion of Markdown emphasis do not add restrictions. [Source](https://github.com/fauu/Kamite/blob/master/COPYING.md)
- **Creative results · documented:** The project documents an interactive reading and OCR setup with source screenshots and multiple engine choices. Accuracy depends on the actual panel, script and OCR configuration. [Source](https://github.com/fauu/Kamite/blob/master/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/fauu/Kamite/blob/master/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/fauu/Kamite/releases/tag/v0.13)
- **Independent use · verified:** A user reports running Kamite with Tesseract on Arch Linux and describes a separate Fedora setup blocker. This corroborates a bounded OCR route. [Source](https://github.com/fauu/Kamite/issues/18)
- **Models, services and costs · documented:** The software’s AGPL terms are distinct from the OCR engine/model, dictionary resources, hosted services and the captured work’s rights. Local engines use device compute. Optional online OCR forms separate service and privacy decisions. [Source](https://github.com/fauu/Kamite/blob/master/README.md)

Artwork, vertical text and unconventional letterforms can lead to bad character ordering. The maker currently calls the app alpha. Source and documentation review. An open installation report describes a working Arch and Tesseract route alongside a Fedora launcher problem. Verify the exact OCR engine and distribution.

### How it uses AI

Kamite connects a captured screen region to a supported OCR engine such as local Manga OCR or Tesseract, then exposes editable text in its browser-facing reading workflow. Model-backed text extraction is selectable. [Source](https://github.com/fauu/Kamite/blob/master/README.md)

### Introduction

Kamite connects a captured screen region to a supported OCR engine such as local Manga OCR or Tesseract, then exposes editable text in its browser-facing reading workflow. Model-backed text extraction is selectable. [Source 1](https://github.com/fauu/Kamite/blob/master/README.md)

### What it is good for

Capture Japanese text from a manga or media reference for local study and dictionary lookup. [Source 1](https://github.com/fauu/Kamite/blob/master/README.md)

### Demo & examples

The project documents an interactive reading and OCR setup with source screenshots and multiple engine choices. Accuracy depends on the actual panel, script and OCR configuration. [Source 1](https://github.com/fauu/Kamite/blob/master/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/fauu/Kamite/blob/master/README.md)

1. Use the Linux distribution package or the project’s Windows release route.
2. Choose a documented OCR engine and configure its supporting runtime.
3. Open the interface with a small rights-cleared Japanese sample.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/fauu/Kamite/blob/master/README.md)

1. Capture a small panel and inspect the recognized text.
2. Check vertical lines and unusual type against the original before dictionary lookup.
3. Keep the reviewed transcript separate from the untouched source image.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/fauu/Kamite/blob/master/README.md)

- **Hardware:** OS support is documented. The chosen OCR engine determines model size and accelerator needs. No universal memory floor was found.
- **Software:** Documented Linux and Windows distribution paths, browser front end and choice of OCR engine. Local Manga OCR and cloud alternatives have different setup.
- **Platforms:** Linux and Windows are documented in the current source. The README states that macOS is planned for a later beta.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/fauu/Kamite/blob/master/COPYING.md) [Source 2](https://github.com/fauu/Kamite/blob/master/README.md)

- **Code:** AGPL-3.0
- **Weights:** The software’s AGPL terms are distinct from the OCR engine/model, dictionary resources, hosted services and the captured work’s rights.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local engines use device compute. Optional online OCR forms separate service and privacy decisions.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/fauu/Kamite/blob/master/README.md)

### Limitations

Artwork, vertical text and unconventional letterforms can lead to bad character ordering. The maker currently calls the app alpha. An open installation report describes a working Arch and Tesseract route alongside a Fedora launcher problem. Verify the exact OCR engine and distribution. [Source 1](https://github.com/fauu/Kamite/blob/master/README.md) [Source 2](https://github.com/fauu/Kamite/issues/18)

### Get the tool

- [Repository](https://github.com/fauu/Kamite)
- [Documentation](https://github.com/fauu/Kamite/blob/master/README.md)

## Diatype

Vector graphics, illustration & textures · Data art & scientific visualization · Browser tools & web media · Accessible media & assistive creation

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Turn a short process description into editable Mermaid code and refine its visual structure.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ajendras/diatype/blob/main/LICENSE)
- **Creative results · documented:** The author supplies an interactive example and documentation for the diagram and restoration controls. The review did not independently run the dependency combination. [Source](https://github.com/ajendras/diatype/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/ajendras/diatype/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/ajendras/diatype/releases/tag/v0.7.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The code grant is separate from the language and voice model terms and the information used in a diagram. Documented local model setup requires no hosted model API key. Model and speech downloads, memory and compute remain its costs. [Source](https://github.com/ajendras/diatype/blob/main/README.md)

Compare generated diagram relationships to source facts. Keep voice transcription optional when privacy or punctuation needs make it unsuitable. Source and documentation review.

### How it uses AI

A configured local Ollama language model synthesizes Mermaid from natural language. Optional faster-whisper converts spoken input, and the tool supports editing and versioned local states. [Source](https://github.com/ajendras/diatype/blob/main/README.md)

### Introduction

A configured local Ollama language model synthesizes Mermaid from natural language. Optional faster-whisper converts spoken input, and the tool supports editing and versioned local states. [Source 1](https://github.com/ajendras/diatype/blob/main/README.md)

### What it is good for

Turn a short process description into editable Mermaid code and refine its visual structure. [Source 1](https://github.com/ajendras/diatype/blob/main/README.md)

### Demo & examples

The author supplies an interactive example and documentation for the diagram and restoration controls. The review did not independently run the dependency combination. [Source 1](https://github.com/ajendras/diatype/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/ajendras/diatype/blob/main/README.md)

1. Install the documented Python package in Python 3.10 or newer.
2. Start a compatible Ollama server with a selected local model.
3. Add the optional speech dependencies only when using voice input.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/ajendras/diatype/blob/main/README.md)

1. Describe a three-step process and inspect the returned Mermaid syntax.
2. Correct any invented labels or relationships and review the diagram preview.
3. Save one version before revising and compare the render against the original brief.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/ajendras/diatype/blob/main/README.md)

- **Hardware:** The selected LLM and optional speech model determine memory and disk. The guide does not give a universal hardware minimum.
- **Software:** Python 3.10+, Ollama model endpoint, optional faster-whisper and recommended FFmpeg for voice input.
- **Platforms:** The local Python CLI and browser interface are documented. Backend model support is platform-specific.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/ajendras/diatype/blob/main/LICENSE) [Source 2](https://github.com/ajendras/diatype/blob/main/README.md)

- **Code:** MIT
- **Weights:** The code grant is separate from the language and voice model terms and the information used in a diagram.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Documented local model setup requires no hosted model API key. Model and speech downloads, memory and compute remain its costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/ajendras/diatype/blob/main/README.md)

### Limitations

Compare generated diagram relationships to source facts. Keep voice transcription optional when privacy or punctuation needs make it unsuitable. [Source 1](https://github.com/ajendras/diatype/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/ajendras/diatype)
- [Documentation](https://github.com/ajendras/diatype/blob/main/README.md)

## CyTools ImageStudio

Images & design · Video, animation & film · VFX, compositing & relighting · Browser tools & web media

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Edit a still or submitted reference image with a reviewable ComfyUI inpainting workflow.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read all AGPLv3 terms and the standard application appendix. The HTTPS reference link changes do not amend the grant. Separate wheels, model nodes and weights have separate terms. [Source](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/LICENSE)
- **Creative results · documented:** The project provides installer locations, workflow configuration and capability documentation. These clarify active and tested-by-author features without independent results for every graph. [Source](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/MrMybal/CyTools_ImageStudio/releases/tag/v0.2.2)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The AGPL app does not establish terms of all workflow nodes or hosted model services. Review independently distributed components and model weights. A locally configured engine uses local hardware. Remote connections can introduce usage fees or media transfer. [Source](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)

Existing graphs can have incompatible nodes or platform limitations. Verify one scoped graph before planning a batch or switching between backend types. Source and documentation review.

### How it uses AI

The desktop tool offers a workflow and inpainting canvas backed by a managed, existing or remote ComfyUI instance. Imported workflows supply actual neural generation and editing. [Source](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)

### Introduction

The desktop tool offers a workflow and inpainting canvas backed by a managed, existing or remote ComfyUI instance. Imported workflows supply actual neural generation and editing. [Source 1](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)

### What it is good for

Edit a still or submitted reference image with a reviewable ComfyUI inpainting workflow. [Source 1](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)

### Demo & examples

The project provides installer locations, workflow configuration and capability documentation. These clarify active and tested-by-author features without independent results for every graph. [Source 1](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)

1. Use the project’s reviewed Windows or Linux release path. The source setup documents a compatible platform wheel for Core 0.14.2 on Windows.
2. Open Connections and select one ComfyUI backend.
3. Import a documented model workflow and check needed nodes and weights.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)

1. Start with a small image and inspect its inpainting mask.
2. Run the source-provided workflow through the selected ComfyUI backend.
3. Compare unchanged regions and edit preview before saving the reviewed asset.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)

- **Hardware:** A model’s engine and device determine VRAM and RAM. The installer alone does not establish resource needs for generation.
- **Software:** Documented Windows source path uses Python 3.11+ and the CyToolsCore wheel. The managed engine needs Git, and graphs need their own model, node and system dependencies.
- **Platforms:** Windows and Linux packages are listed. Remote ComfyUI compatibility and other native ports depend on the selected installation path.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/LICENSE) [Source 2](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)

- **Code:** AGPL-3.0
- **Weights:** The AGPL app does not establish terms of all workflow nodes or hosted model services. Review independently distributed components and model weights.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** A locally configured engine uses local hardware. Remote connections can introduce usage fees or media transfer.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)

### Limitations

Existing graphs can have incompatible nodes or platform limitations. Verify one scoped graph before planning a batch or switching between backend types. [Source 1](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/MrMybal/CyTools_ImageStudio)
- [Documentation](https://github.com/MrMybal/CyTools_ImageStudio/blob/main/README.md)

## Game Assets Maker

Games & production pipelines · Video, animation & film · Images & design · Editing, captions & post-production

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Convert a short recorded movement into transparent sprite frames and inspect matte edges before import into a game.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/hyhy111/game-assets-maker/blob/main/LICENSE)
- **Creative results · documented:** The bilingual upstream docs show a staged workflow with preview and manual correction. Weight and acceleration options differ between the Windows and macOS packages. [Source](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/hyhy111/game-assets-maker/releases/tag/v1.0.5)
- **Independent use · verified:** A user compares background removal on the same video via the desktop app and agent workflow. Their desktop attempt removed much of the subject. The maintainer explains that parameter choices and difficult edges affect the result. [Source](https://github.com/hyhy111/game-assets-maker/issues/2)
- **Models, services and costs · documented:** Application code is MIT. Model weights, original footage and game-asset rights depend on their own sources. Local generation needs model download and frame storage. No required inference-service account is documented for this cutout route. [Source](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)

Motion blur and fine transparent details require frame checks. Re-extracting frames can invalidate later edits, so keep an untouched copy of the source material. Source and documentation review. An independent comparison reports inconsistent frame mattes between routes. Inspect exported alpha on a few distinct frames before processing an entire clip.

### How it uses AI

The workflow extracts frames and applies a local learned U²-Net or BiRefNet matting model. The UI aligns and refines frames after the background is removed. [Source](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)

### Introduction

The workflow extracts frames and applies a local learned U²-Net or BiRefNet matting model. The UI aligns and refines frames after the background is removed. [Source 1](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)

### What it is good for

Convert a short recorded movement into transparent sprite frames and inspect matte edges before import into a game. [Source 1](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)

### Demo & examples

The bilingual upstream docs show a staged workflow with preview and manual correction. Weight and acceleration options differ between the Windows and macOS packages. [Source 1](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)

1. Choose the official package and verify the release checksum for the platform you use.
2. Follow the documented OS prerequisites, then download a supported matting model.
3. Load a sample in a new project and confirm the intended CPU/GPU status.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)

1. Select a short loop and extract a modest number of frames.
2. Run background removal and inspect fine silhouette details while stepping through frames.
3. Touch up edges and verify the resulting sprite frames before handing them to your engine.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)

- **Hardware:** The source documents CPU and optional supported NVIDIA CUDA on Windows and selected Mac matting routes. It does not state one VRAM minimum for all models.
- **Software:** Windows WebView2 is documented. The downloaded model is selected separately. Platform-specific paths list U²-Net and BiRefNet variants.
- **Platforms:** Windows x64 and Apple Silicon macOS releases are documented. Intel Mac and Linux binaries were not listed. The README describes the status of signing.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/hyhy111/game-assets-maker/blob/main/LICENSE) [Source 2](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)

- **Code:** MIT
- **Weights:** Application code is MIT. Model weights, original footage and game-asset rights depend on their own sources.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local generation needs model download and frame storage. No required inference-service account is documented for this cutout route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)

### Limitations

Motion blur and fine transparent details require frame checks. Re-extracting frames can invalidate later edits, so keep an untouched copy of the source material. An independent comparison reports inconsistent frame mattes between routes. Inspect exported alpha on a few distinct frames before processing an entire clip. [Source 1](https://github.com/hyhy111/game-assets-maker/blob/main/README.md) [Source 2](https://github.com/hyhy111/game-assets-maker/issues/2)

### Get the tool

- [Repository](https://github.com/hyhy111/game-assets-maker)
- [Documentation](https://github.com/hyhy111/game-assets-maker/blob/main/README.md)

## Blockout AI Game Assets

Games & production pipelines · Images & design · Vector graphics, illustration & textures

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Design a small sprite layout as a YAML blockout, verify it for free, then test model output for one sheet.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/codezerg/blockout-ai-game-assets/blob/main/LICENSE)
- **Creative results · documented:** The maintainer documents a UI-kit sketch, fake preview and dry run alongside the live request path. The dry run verifies request shape and does not establish creative results. [Source](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT applies to the tool. The generation model, provider account, source design and output asset permissions have separate terms. The sketch, fake and dry-run modes avoid provider charges. Real model requests incur provider usage charges under the selected plan. [Source](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)

Fake backend success verifies extraction and manifest plumbing, not final image quality. Inspect any generated asset’s edges and consistency before importing it. Source and documentation review.

### How it uses AI

The CLI maps coordinate and shape constraints into a provider generation request, then aligns and extracts sprite assets and a manifest. A deterministic fake backend exercises the pipeline without a real model call. [Source](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)

### Introduction

The CLI maps coordinate and shape constraints into a provider generation request, then aligns and extracts sprite assets and a manifest. A deterministic fake backend exercises the pipeline without a real model call. [Source 1](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)

### What it is good for

Design a small sprite layout as a YAML blockout, verify it for free, then test model output for one sheet. [Source 1](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)

### Demo & examples

The maintainer documents a UI-kit sketch, fake preview and dry run alongside the live request path. The dry run verifies request shape and does not establish creative results. [Source 1](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)

1. Install the documented Go CLI with Go 1.27+ or build from the reviewed checkout.
2. Run the sample with the fake backend and inspect its output layout.
3. Choose and authorize the documented OpenRouter provider for a real generation run.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)

1. Make a small YAML sheet with a few named boxes.
2. Confirm the preview, manifest and exact planned request before choosing whether to use the live backend.
3. Inspect edge extraction and naming on the generated PNG assets.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)

- **Hardware:** The CLI uses no published local accelerator minimum for the hosted generation path. The source states Go requirements and uses local image files.
- **Software:** Go 1.27+ for the CLI. A provider key is needed only for real hosted generation.
- **Platforms:** A Go CLI and file-based handoff are documented. No operating-system release matrix was verified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/codezerg/blockout-ai-game-assets/blob/main/LICENSE) [Source 2](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT applies to the tool. The generation model, provider account, source design and output asset permissions have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The sketch, fake and dry-run modes avoid provider charges. Real model requests incur provider usage charges under the selected plan.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)

### Limitations

Fake backend success verifies extraction and manifest plumbing, not final image quality. Inspect any generated asset’s edges and consistency before importing it. [Source 1](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/codezerg/blockout-ai-game-assets)
- [Documentation](https://github.com/codezerg/blockout-ai-game-assets/blob/main/README.md)

## VoiceToText Studio

Editing, captions & post-production · Accessible media & assistive creation · Archives, media restoration & collections · Audio, music & voice

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Create an editable transcript from a short clip and review it before publishing timed captions.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/yekaweb/VoiceToText-Studio/blob/main/LICENSE)
- **Creative results · documented:** The project’s Persian and English quick start describes a Windows installer and a roadmap for other platforms. It does not establish the same workflow on proposed ports. [Source](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/yekaweb/VoiceToText-Studio/releases/tag/v4.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Check chosen speech/translation weight and provider terms independently of the project software grant. The processing and billing model depends on the configured backend. Keep experimental ports separate from the verified installer path. [Source](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)

Review segmentation and bilingual text yourself. The source conversion and deliverable quality were not independently reproduced. Source and documentation review.

### How it uses AI

The Windows studio links recognition, caption and translation workflows in an authoring interface. Its local and service-backed engine choices require separate setup. [Source](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)

### Introduction

The Windows studio links recognition, caption and translation workflows in an authoring interface. Its local and service-backed engine choices require separate setup. [Source 1](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)

### What it is good for

Create an editable transcript from a short clip and review it before publishing timed captions. [Source 1](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)

### Demo & examples

The project’s Persian and English quick start describes a Windows installer and a roadmap for other platforms. It does not establish the same workflow on proposed ports. [Source 1](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)

1. Review the project’s published Windows installer and the model settings.
2. Configure the documented speech route and begin with a short recording.
3. Confirm any optional translation provider before activating it.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)

1. Import a rights-cleared clip and transcribe it with one supported engine.
2. Compare words and named entities against the source audio.
3. Inspect caption timing and the saved format before publishing.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)

- **Hardware:** The current documentation does not give a universal memory or GPU floor for all available recognition models.
- **Software:** Windows distribution and the configured speech model or service. Translation features can have their own dependencies.
- **Platforms:** Windows is documented for the current installer. Linux and macOS UI work is described in the porting roadmap.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/yekaweb/VoiceToText-Studio/blob/main/LICENSE) [Source 2](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)

- **Code:** MIT
- **Weights:** Check chosen speech/translation weight and provider terms independently of the project software grant.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The processing and billing model depends on the configured backend. Keep experimental ports separate from the verified installer path.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)

### Limitations

Review segmentation and bilingual text yourself. The source conversion and deliverable quality were not independently reproduced. [Source 1](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/yekaweb/VoiceToText-Studio)
- [Documentation](https://github.com/yekaweb/VoiceToText-Studio/blob/main/README.md)

## Geny Avatar

Avatars, digital humans & lip sync · Vector graphics, illustration & textures · Games & production pipelines

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Try repainting one layer of a rights-cleared 2D puppet and compare the revision in its existing rig.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/CocoRoF/geny-avatar/blob/main/LICENSE)
- **Creative results · documented:** The source documents a per-region before-and-after workflow, multi-runtime import and animation previews. The author still lists several documentation screenshot gaps. [Source](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Apache 2.0 applies to own code. OpenAI and Replicate terms, the selected SAM model, Cubism/Spine runtimes, fonts and puppet assets need separate review. Local editing and previews use device compute. Regional image generation and hosted segmentation route media to configured providers and may incur charges. [Source](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)

Check usage rights for each imported puppet and runtime. Keep generated textures, expression preview and the original rig as separate reviewable items. Source and documentation review.

### How it uses AI

The web editor uses SAM through Replicate for auto-segmentation and a configured image-editing model for regional texture changes. Browser state and layer variants allow comparison before exporting an avatar bundle. [Source](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)

### Introduction

The web editor uses SAM through Replicate for auto-segmentation and a configured image-editing model for regional texture changes. Browser state and layer variants allow comparison before exporting an avatar bundle. [Source 1](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)

### What it is good for

Try repainting one layer of a rights-cleared 2D puppet and compare the revision in its existing rig. [Source 1](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)

### Demo & examples

The source documents a per-region before-and-after workflow, multi-runtime import and animation previews. The author still lists several documentation screenshot gaps. [Source 1](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)

1. Review the source’s pnpm development setup and start the Next.js app locally.
2. Use an original or licensed puppet and choose one supported runtime.
3. Configure and authorize the selected segmentation and texture endpoints only after reviewing their terms.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)

1. Import one puppet and check how the original layers animate.
2. Mask a small texture area, then compare the generated variant against the original.
3. Review rigging, texture edges and the bundle’s licensing metadata before export.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)

- **Hardware:** Browser and service routes determine compute and memory. The source does not document a universal GPU minimum.
- **Software:** Next.js 15, React 19 and pnpm 10. The editor uses Pixi.js, formats including Cubism and Spine, and separate service integrations for model features.
- **Platforms:** Local development web app with browser preview. The available puppet-runtime versions are documented separately from browser or device compatibility.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/CocoRoF/geny-avatar/blob/main/LICENSE) [Source 2](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** Apache 2.0 applies to own code. OpenAI and Replicate terms, the selected SAM model, Cubism/Spine runtimes, fonts and puppet assets need separate review.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local editing and previews use device compute. Regional image generation and hosted segmentation route media to configured providers and may incur charges.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)

### Limitations

Check usage rights for each imported puppet and runtime. Keep generated textures, expression preview and the original rig as separate reviewable items. [Source 1](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/CocoRoF/geny-avatar)
- [Documentation](https://github.com/CocoRoF/geny-avatar/blob/main/README.md)

## Out of Body

WebXR, VR & AR · Photogrammetry, scanning & neural rendering · Mobile, edge & on-device creation · Video, animation & film · 3D, reconstruction & assets

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a third-person view of a small captured space from an iPhone, starting with the documented synthetic simulator.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/alanfeiyuchang/out-of-body/blob/main/LICENSE)
- **Creative results · documented:** The author supplies a synthetic-room simulator and a phone workflow. The simulator is useful for controls and rendering. It does not validate a real scan or the optional server. [Source](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The repository’s MIT grant is separate from the depth model, Difix, custom refinements and datasets. The project notes that several referenced third-party assets have non-commercial terms. The simulator can run free of model downloads. Phone capture and an optional GPU server require additional hardware, compute and storage. [Source](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)

Assess phone tracking, viewpoints and latency on the actual scene. The optional server setup is described as an author environment that needs adaptation. Source and documentation review.

### How it uses AI

ARKit supplies the camera pose and a Core ML depth model estimates depth for the app’s spatial reconstruction. An optional GPU server can run a diffusion refinement step while the capture keeps responding. [Source](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)

### Introduction

ARKit supplies the camera pose and a Core ML depth model estimates depth for the app’s spatial reconstruction. An optional GPU server can run a diffusion refinement step while the capture keeps responding. [Source 1](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)

### What it is good for

Prototype a third-person view of a small captured space from an iPhone, starting with the documented synthetic simulator. [Source 1](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)

### Demo & examples

The author supplies a synthetic-room simulator and a phone workflow. The simulator is useful for controls and rendering. It does not validate a real scan or the optional server. [Source 1](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)

1. Set up Xcode and XcodeGen on the documented Mac development route.
2. Run the synthetic simulator example before trying a phone capture.
3. For the device route, configure signing and the source’s depth-model asset. Configure the optional server only if the selected rights and compute are available.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)

1. Use the synthetic example to understand view changes.
2. Capture a small, rights-cleared space on a compatible phone and compare the base render with the optional refined route separately.
3. Inspect alignment and temporal stability across a few camera views.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)

- **Hardware:** The documented mobile route uses an iPhone capable of the cited ARKit/Core ML path. The author’s optional Linux server example uses an RTX 4090, without establishing a general minimum.
- **Software:** Xcode and XcodeGen for build, ARKit and Core ML for device use. The optional server requires a separate GPU and model environment.
- **Platforms:** iOS build from macOS/Xcode is the documented client route. The separate model server is described on Linux.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/alanfeiyuchang/out-of-body/blob/main/LICENSE) [Source 2](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)

- **Code:** MIT
- **Weights:** The repository’s MIT grant is separate from the depth model, Difix, custom refinements and datasets. The project notes that several referenced third-party assets have non-commercial terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The simulator can run free of model downloads. Phone capture and an optional GPU server require additional hardware, compute and storage.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)

### Limitations

Assess phone tracking, viewpoints and latency on the actual scene. The optional server setup is described as an author environment that needs adaptation. [Source 1](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/alanfeiyuchang/out-of-body)
- [Documentation](https://github.com/alanfeiyuchang/out-of-body/blob/main/README.md)

## XSXB Mocap

Motion capture & character animation · Model-assisted rotoscoping and character animation · 3D, reconstruction & assets

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Fit an editable quadruped motion study to a rig from two synchronized views.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/LICENSE)
- **Creative results · documented:** The authors publish front/side comparison sheets for a cat and report where they see drift and fitting errors. This is useful evidence for deciding which areas to review manually. [Source](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Software, DINOv2 weights, the optional generated video provider and all rigs and source clips have separate terms. Local training and fitting require hardware and storage. Using an external video generator introduces provider terms and possible charges. [Source](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)

The author reports drift and imperfect fitted motion. Inspect keyed joints on the specific rig and keep the source animation editable. Source and documentation review.

### How it uses AI

A DINOv2-based keypoint detector trained using synthetic renders of the user’s rig finds corresponding landmarks. Triangulation and a constrained fit apply the inferred movement to the source skeleton. [Source](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)

### Introduction

A DINOv2-based keypoint detector trained using synthetic renders of the user’s rig finds corresponding landmarks. Triangulation and a constrained fit apply the inferred movement to the source skeleton. [Source 1](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)

### What it is good for

Fit an editable quadruped motion study to a rig from two synchronized views. [Source 1](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)

### Demo & examples

The authors publish front/side comparison sheets for a cat and report where they see drift and fitting errors. This is useful evidence for deciding which areas to review manually. [Source 1](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)

1. Review the Windows setup or documented Linux CUDA dependency route.
2. Configure Blender 4.2 or later and the pinned PyTorch/CUDA environment.
3. Select a source rig and separately review the DINOv2 weights and any video-model route.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)

1. Import a clean rig and check its proposed bone/keypoint mapping.
2. Prepare matched front and side inputs, then use the sample fitting route.
3. Inspect joints, paws and timing before exporting or editing the animation.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)

- **Hardware:** The documentation names an RTX 5060 Ti with 16 GB as a test GPU and says training uses part of that VRAM. It does not establish a universal minimum.
- **Software:** Windows or Linux, CUDA PyTorch, DINOv2-base asset and headless Blender 4.2+ in the documented pipeline.
- **Platforms:** Windows 10/11 and Linux CUDA routes are documented. Blender 5.1.2 appears in author testing. Non-CUDA paths are not established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/LICENSE) [Source 2](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)

- **Code:** MIT
- **Weights:** Software, DINOv2 weights, the optional generated video provider and all rigs and source clips have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local training and fitting require hardware and storage. Using an external video generator introduces provider terms and possible charges.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)

### Limitations

The author reports drift and imperfect fitted motion. Inspect keyed joints on the specific rig and keep the source animation editable. [Source 1](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/sparklecatta-lang/XSXB-Mocap)
- [Documentation](https://github.com/sparklecatta-lang/XSXB-Mocap/blob/main/README.md)

## Image Alt Generator

Accessible media & assistive creation · Browser tools & web media · Creative publishing & presentation

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Draft alt text for one WordPress Media Library item and edit it for its role in the page.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/LICENSE)
- **Creative results · documented:** The author provides a Media Library screenshot and plugin settings guidance. It demonstrates the interface rather than proving accessibility across different page contexts. [Source](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT covers the plugin. The hosted model and source media have separate terms and data-handling obligations. The model provider may charge for requests according to the selected account. Image processing is remote for the scoped route. [Source](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)

Model descriptions can be inaccurate, verbose or contextually unsuitable. Apply the page’s accessibility and privacy review before publishing. Source and documentation review.

### How it uses AI

The plugin sends a selected image and optional context to a configured Gemini model and returns a proposed alt text, title or description for editorial review. [Source](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)

### Introduction

The plugin sends a selected image and optional context to a configured Gemini model and returns a proposed alt text, title or description for editorial review. [Source 1](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)

### What it is good for

Draft alt text for one WordPress Media Library item and edit it for its role in the page. [Source 1](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)

### Demo & examples

The author provides a Media Library screenshot and plugin settings guidance. It demonstrates the interface rather than proving accessibility across different page contexts. [Source 1](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)

1. Use the documented WordPress plug-in install or Composer path and check PHP support.
2. Configure a permitted Gemini API key through the plug-in settings.
3. Test first with one non-sensitive image.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)

1. Open a selected image in the Media Library and request a draft description.
2. Check the short alt text against what a reader needs on that page, including whether the image is decorative.
3. Save the reviewed field and preview the page’s accessible output.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)

- **Hardware:** The cloud model route has no local GPU minimum documented. The WordPress host controls the website’s runtime resources.
- **Software:** WordPress 6.0+ and PHP 7.4+ per the repository. Gemini API access is required for the AI step.
- **Platforms:** A WordPress host and browser admin panel are the documented route. It is an integration rather than a separate desktop app.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/LICENSE) [Source 2](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT covers the plugin. The hosted model and source media have separate terms and data-handling obligations.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The model provider may charge for requests according to the selected account. Image processing is remote for the scoped route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)

### Limitations

Model descriptions can be inaccurate, verbose or contextually unsuitable. Apply the page’s accessibility and privacy review before publishing. [Source 1](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/FourthCoastWeb/Image-Alt-Generator)
- [Documentation](https://github.com/FourthCoastWeb/Image-Alt-Generator/blob/main/README.md)

## Datly

Data art & scientific visualization · Creative publishing & presentation · Computational art & creative coding

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Explore a small creative dataset and verify the calculated data that a chart will communicate.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/arpanjot-coding/Datly/blob/main/LICENSE)
- **Creative results · documented:** The maintainer describes a source table and chart inspection workflow, with encoding shelves and exports. No independent test of numeric accuracy or generated chart correctness was established. [Source](https://github.com/arpanjot-coding/Datly/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/arpanjot-coding/Datly/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/arpanjot-coding/Datly/releases/tag/v0.8.0-beta)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT application grant does not apply to data feeds, local model weights or hosted LLM usage conditions. A local model requires its own hardware. External model or data services may charge and apply different confidentiality terms. [Source](https://github.com/arpanjot-coding/Datly/blob/main/README.md)

Check calculated data and semantic mappings as well as the final visual. The documentation does not make generated analytics an authority. Source and documentation review.

### How it uses AI

A selected language model can propose chart encodings and data transformations. The workspace keeps the prompt, code, derived table and Vega-Lite view in a thread, allowing an artist or editor to inspect each stage. [Source](https://github.com/arpanjot-coding/Datly/blob/main/README.md)

### Introduction

A selected language model can propose chart encodings and data transformations. The workspace keeps the prompt, code, derived table and Vega-Lite view in a thread, allowing an artist or editor to inspect each stage. [Source 1](https://github.com/arpanjot-coding/Datly/blob/main/README.md)

### What it is good for

Explore a small creative dataset and verify the calculated data that a chart will communicate. [Source 1](https://github.com/arpanjot-coding/Datly/blob/main/README.md)

### Demo & examples

The maintainer describes a source table and chart inspection workflow, with encoding shelves and exports. No independent test of numeric accuracy or generated chart correctness was established. [Source 1](https://github.com/arpanjot-coding/Datly/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/arpanjot-coding/Datly/blob/main/README.md)

1. Use the current documented desktop build for your platform or the source installation guide.
2. Configure a permitted local or remote model route and start with a non-sensitive CSV.
3. Confirm the chart and data thread are available before setting any external data connector.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/arpanjot-coding/Datly/blob/main/README.md)

1. Ask for a modest chart with specified axes and grouping.
2. Inspect the generated transform, compare the underlying table with original records and correct the encodings.
3. Export a reviewed result only after checking labeling and summary statistics.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/arpanjot-coding/Datly/blob/main/README.md)

- **Hardware:** Python and desktop prerequisites are given. Compute and storage depend on data size and the selected inference host.
- **Software:** The source path documents Python 3.11+, uv and Yarn. The tool uses chart/table libraries and integrates models through LiteLLM.
- **Platforms:** Windows, macOS and Linux release formats are listed by the project. Provider and data-connector availability differ by host.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/arpanjot-coding/Datly/blob/main/LICENSE) [Source 2](https://github.com/arpanjot-coding/Datly/blob/main/README.md)

- **Code:** MIT
- **Weights:** The MIT application grant does not apply to data feeds, local model weights or hosted LLM usage conditions.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** A local model requires its own hardware. External model or data services may charge and apply different confidentiality terms.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/arpanjot-coding/Datly/blob/main/README.md)

### Limitations

Check calculated data and semantic mappings as well as the final visual. The documentation does not make generated analytics an authority. [Source 1](https://github.com/arpanjot-coding/Datly/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/arpanjot-coding/Datly)
- [Documentation](https://github.com/arpanjot-coding/Datly/blob/main/README.md)

## AI Video Lab

Creative learning & authoring · Storyboarding, narrative & comics · Video, animation & film · Audio, music & voice

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Create and inspect one short storyboard-to-cut exercise with separately rerunnable stages.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/zseagate/ai-video-lab/blob/master/LICENSE)
- **Creative results · documented:** The Chinese source provides an example script and a staged demo from import through QC. It distinguishes low-spec keyframe motion from model-generated video. [Source](https://github.com/zseagate/ai-video-lab/blob/master/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/zseagate/ai-video-lab/blob/master/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT lab code is separate from its optional LLM, generated video services and any media or voices used in an exercise. A baseline example can use local assets and compute. Hosted video or sound and the full local video-model route have separate costs. [Source](https://github.com/zseagate/ai-video-lab/blob/master/README.md)

Inspect artifacts after each input change. An offline keyframe route does not validate neural motion or likeness consistency. Source and documentation review.

### How it uses AI

The local lab can use a small Qwen2.5 model to revise structured shot prompts and can use optional model-backed video routes. Its rule-only path supports an offline baseline. [Source](https://github.com/zseagate/ai-video-lab/blob/master/README.md)

### Introduction

The local lab can use a small Qwen2.5 model to revise structured shot prompts and can use optional model-backed video routes. Its rule-only path supports an offline baseline. [Source 1](https://github.com/zseagate/ai-video-lab/blob/master/README.md)

### What it is good for

Create and inspect one short storyboard-to-cut exercise with separately rerunnable stages. [Source 1](https://github.com/zseagate/ai-video-lab/blob/master/README.md)

### Demo & examples

The Chinese source provides an example script and a staged demo from import through QC. It distinguishes low-spec keyframe motion from model-generated video. [Source 1](https://github.com/zseagate/ai-video-lab/blob/master/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/zseagate/ai-video-lab/blob/master/README.md)

1. Check the documented Python and FFmpeg environment with the lab’s doctor command.
2. Start with the bundled demonstration route before optionally adding the documented GGUF model.
3. Select one output engine and check its separate requirements.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/zseagate/ai-video-lab/blob/master/README.md)

1. Import the example and review what each shot is meant to do.
2. Generate a storyboard, compare a single optional model-enhanced prompt and render a short sequence.
3. Inspect the exported timing and QC output against the intended edit.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/zseagate/ai-video-lab/blob/master/README.md)

- **Hardware:** The source gives a low-spec demonstration configuration for keyframe-based motion. It does not provide a common hardware minimum for all generation backends.
- **Software:** Python, FFmpeg and optionally llama-cpp-python with a selected local Qwen2.5 GGUF. Available media and audio engines have separate requirements.
- **Platforms:** The project shows a PowerShell launch path and Python tools. Some baseline or voice routes depend on the host. Complete platform parity was not verified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/zseagate/ai-video-lab/blob/master/LICENSE) [Source 2](https://github.com/zseagate/ai-video-lab/blob/master/README.md)

- **Code:** MIT
- **Weights:** The MIT lab code is separate from its optional LLM, generated video services and any media or voices used in an exercise.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** A baseline example can use local assets and compute. Hosted video or sound and the full local video-model route have separate costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/zseagate/ai-video-lab/blob/master/README.md)

### Limitations

Inspect artifacts after each input change. An offline keyframe route does not validate neural motion or likeness consistency. [Source 1](https://github.com/zseagate/ai-video-lab/blob/master/README.md)

### Get the tool

- [Repository](https://github.com/zseagate/ai-video-lab)
- [Documentation](https://github.com/zseagate/ai-video-lab/blob/master/README.md)

## MediaNest AI

Archives, media restoration & collections · Video, animation & film · Data art & scientific visualization · Browser tools & web media

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Explore a local media archive design that separates original files from searchable metadata.

Evidence checked: 2026-11-29. No local execution implied.

Why Experimental: The maintainer labels the application in development and lists hosted activation, live inference benchmarking and two-user isolation testing as unfinished. https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/LICENSE)
- **Creative results · documented:** The source documents upload, gallery previews and steps for later stages. It explicitly leaves live inference benchmarking, cross-device setup and multi-user isolation unresolved. [Source](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT application grant is separate from the local model and original photos. Face-vector data requires appropriate consent and handling. Local originals, thumbnails and indexing consume storage and compute. The chosen network/metadata hosting and model route can introduce other costs. [Source](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)

The project is in development. Review its current implementation and account isolation in an empty workspace before any real deployment. Source and documentation review.

### How it uses AI

The project materials describe a local worker path for model-derived indexing and search, including face-vector queries, alongside a React gallery and metadata service. Model configuration and currently implemented components vary. [Source](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)

### Introduction

The project materials describe a local worker path for model-derived indexing and search, including face-vector queries, alongside a React gallery and metadata service. Model configuration and currently implemented components vary. [Source 1](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)

### What it is good for

Explore a local media archive design that separates original files from searchable metadata. [Source 1](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)

### Demo & examples

The source documents upload, gallery previews and steps for later stages. It explicitly leaves live inference benchmarking, cross-device setup and multi-user isolation unresolved. [Source 1](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)

1. Review the upstream Windows PC storage and next-stage setup documents.
2. Set up the documented local storage, metadata backend and frontend. Install the model worker only for a scoped test.
3. Keep the first test collection private and small.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)

1. Ingest a few rights-cleared or synthetic photos and inspect the gallery and tags.
2. Check that any vector index is populated by the documented local worker and compare a query with expected assets.
3. Record any unimplemented or unsupported route before planning real use.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)

- **Hardware:** The local model and storage path determine hardware. General production RAM, VRAM and capacity are not documented.
- **Software:** React frontend, FastAPI metadata backend and the documented local media tools, migrations and optional inference model.
- **Platforms:** The source has a Windows local storage setup and browser client. Hosted and remote-device paths remain subject to separate checks.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/LICENSE) [Source 2](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source 3](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)

- **Code:** MIT
- **Weights:** The MIT application grant is separate from the local model and original photos. Face-vector data requires appropriate consent and handling.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local originals, thumbnails and indexing consume storage and compute. The chosen network/metadata hosting and model route can introduce other costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)

### Limitations

The project is in development. Review its current implementation and account isolation in an empty workspace before any real deployment. [Source 1](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/asadsaifi2021/MediaNest-AI/main/docs/NEXT_STAGE_SETUP.md)

### Get the tool

- [Repository](https://github.com/asadsaifi2021/MediaNest-AI)
- [Documentation](https://github.com/asadsaifi2021/MediaNest-AI/blob/main/README.md)

## Lumbridge Tera

3D, reconstruction & assets · Games & production pipelines · Video, animation & film · WebXR, VR & AR

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Build a small world with editable scene data and render a camera test for review.

Evidence checked: 2026-11-29. No local execution implied.

Why Experimental: The README explicitly identifies photo-to-splat and photo-to-model GPU workers as import-checked only, with end-to-end GPU validation unfinished. https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md

- **Open-source software license · verified:** Read all Apache 2.0 terms and compared the complete document, including the appendix naming Lumbridge Corp. Model workers, weights and scene assets have separate scopes. [Source](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/LICENSE)
- **Creative results · documented:** The source includes showcase worlds and a scripted MP4 route. The authors specifically say the GPU generation backends were import-checked but lacked an end-to-end GPU run. [Source](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/lumbridge-corp/lumbridge-tera/releases/tag/v0.3.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The Apache code grant is separate from models, an installed agent host and scene assets. Verify weights and data before using experimental GPU jobs. Local rendering uses compute and storage. Optional generations or external model services can require a separate GPU or account. [Source](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)

Authoring interfaces are pre-1.0 and the image-to-3D GPU workers lack current end-to-end execution evidence. Source and documentation review.

### How it uses AI

A configured model agent can create and edit a structured scene through the project’s MCP layer and inspect rendered snapshots. Optional image-to-asset workers are separate from that authoring path. [Source](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)

### Introduction

A configured model agent can create and edit a structured scene through the project’s MCP layer and inspect rendered snapshots. Optional image-to-asset workers are separate from that authoring path. [Source 1](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)

### What it is good for

Build a small world with editable scene data and render a camera test for review. [Source 1](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)

### Demo & examples

The source includes showcase worlds and a scripted MP4 route. The authors specifically say the GPU generation backends were import-checked but lacked an end-to-end GPU run. [Source 1](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)

1. On the reference Linux setup, obtain Node 22.18+, Git, Chrome and FFmpeg for video.
2. Install the checked-out project dependencies and run its example viewer.
3. Configure the acknowledged agent host separately when testing scene authoring.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)

1. Open a supplied world and request one explicit editable scene change.
2. Inspect the resulting JSON and render one snapshot from a controlled camera.
3. Try the documented deterministic video route using the same scene data.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)

- **Hardware:** The authors document rendering tests on a desktop AMD GPU and WebGPU/WebGL 2. Photo-to-asset worker hardware and performance are not established.
- **Software:** Node 22.18+, Chrome, Git and FFmpeg in the documented route. External agent and optional generation-worker environments are separate.
- **Platforms:** Linux was the reported reference platform. Viewer and CLI routes on macOS and Windows are listed as untested. Browser preview is separate.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/LICENSE) [Source 2](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** The Apache code grant is separate from models, an installed agent host and scene assets. Verify weights and data before using experimental GPU jobs.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local rendering uses compute and storage. Optional generations or external model services can require a separate GPU or account.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)

### Limitations

Authoring interfaces are pre-1.0 and the image-to-3D GPU workers lack current end-to-end execution evidence. [Source 1](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/lumbridge-corp/lumbridge-tera)
- [Documentation](https://github.com/lumbridge-corp/lumbridge-tera/blob/main/README.md)

## OpenSCQ30 5D AI Studio

Spatial audio & volumetric media · Machine-assisted spatial sound and surround post · Audio, music & voice

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Audition a rights-cleared music file with four-component model separation and compare a binaural monitoring route.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read the complete GPLv3 grant and standard application instructions. The root file uses the GPL license URL in place of the general licensing tutorial. StemgenRT weight terms are documented separately. [Source](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/LICENSE)
- **Creative results · documented:** The maintainer publishes a list of test settings, diagnostics and file audition controls. The source’s reported latency was not independently verified. [Source](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/khyltarras-art/openscq30-5d-ai-studio/releases/tag/v2.5.1)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** GPL source grant. The documented StemgenRT weights are CC BY-NC-SA 4.0. They do not support an unrestricted commercial inference claim. Other HRIR assets and drivers have separate terms. The described file audition is local with packaged weights. Optional routing and hardware can have additional terms or costs. [Source](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)

Do not confuse the media separation model with the spatial interpolation route or take author latency claims as general hardware guarantees. Source and documentation review.

### How it uses AI

The project describes a locally embedded StemgenRT causal separator for vocals, bass, drums and other. Its separate spatial monitor uses HRIR convolution. The code and model paths are distinct. [Source](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)

### Introduction

The project describes a locally embedded StemgenRT causal separator for vocals, bass, drums and other. Its separate spatial monitor uses HRIR convolution. The code and model paths are distinct. [Source 1](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)

### What it is good for

Audition a rights-cleared music file with four-component model separation and compare a binaural monitoring route. [Source 1](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)

### Demo & examples

The maintainer publishes a list of test settings, diagnostics and file audition controls. The source’s reported latency was not independently verified. [Source 1](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)

1. Review the current release and its embedded-weight notices before downloading the Windows executable.
2. Use the documented local file audition path, which avoids the optional system audio driver.
3. Check the CPU and device compatibility for the selected monitoring output.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)

1. Open a short owned or licensed track in file audition.
2. Compare an isolated component and then the binaural monitor path.
3. Listen for artifacts and inspect service or package terms before using the workflow commercially.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)

- **Hardware:** Windows x64 is documented and the separator path describes AVX2, FMA and F16C instructions. The executable is described as roughly 35 MB. GPU requirements vary for optional video tools.
- **Software:** Native Rust release with embedded assets. Live system routing can use separate VB-Cable. The optional video tools use Direct3D 11.
- **Platforms:** Windows 10 and 11 x64 file audition is the scoped route. The README lists device-specific Bluetooth and live audio options separately.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/LICENSE) [Source 2](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)

- **Code:** GPL-3.0
- **Weights:** GPL source grant. The documented StemgenRT weights are CC BY-NC-SA 4.0. They do not support an unrestricted commercial inference claim. Other HRIR assets and drivers have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The described file audition is local with packaged weights. Optional routing and hardware can have additional terms or costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)

### Limitations

Do not confuse the media separation model with the spatial interpolation route or take author latency claims as general hardware guarantees. [Source 1](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/khyltarras-art/openscq30-5d-ai-studio)
- [Documentation](https://github.com/khyltarras-art/openscq30-5d-ai-studio/blob/main/README.md)

## Masyv Enhance

Images & design · Vector graphics, illustration & textures · Photography, restoration & color

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Upscale a local image and compare neural results with classical vector tracing as separate export choices.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Manavarya09/masyv-enhance/blob/main/LICENSE)
- **Creative results · documented:** The repository provides single-image and batch examples with named modes. It supplies no independent check of restoration fidelity or precise performance bounds. [Source](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT code, separately sourced Real-ESRGAN weights and input asset rights have distinct scopes. Local compute, downloads and disk are the costs of the scoped path. No required hosted generation service is documented. [Source](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)

Upscaling may invent subtle detail. Compare output formats and coverage of transparency and fine strokes. Source and documentation review.

### How it uses AI

Real-ESRGAN via ONNX Runtime is the documented model-based super-resolution path. The application also offers image cleanup and separate SVG tracing operations. [Source](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)

### Introduction

Real-ESRGAN via ONNX Runtime is the documented model-based super-resolution path. The application also offers image cleanup and separate SVG tracing operations. [Source 1](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)

### What it is good for

Upscale a local image and compare neural results with classical vector tracing as separate export choices. [Source 1](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)

### Demo & examples

The repository provides single-image and batch examples with named modes. It supplies no independent check of restoration fidelity or precise performance bounds. [Source 1](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)

1. Choose the documented release or use the reviewed Rust and Node source build route.
2. Obtain the specified ONNX assets for the neural upscale mode.
3. Use local sample files and keep separate output paths.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)

1. Run a single upscale on an owned test image and compare edges at matched zoom.
2. Try SVG export separately if its source mode suits the artwork.
3. Check batch format and quality options on copies before using a large folder.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)

- **Hardware:** The source reports roughly 67 MB for its optional AI model set. Accelerator and system-memory minimums were not established.
- **Software:** The source-build instructions cite Rust 1.80+, Node.js 18+ and selected ONNX model assets.
- **Platforms:** A CLI/source build and local file workflow are documented. Support for a particular host’s inference runtime requires verification.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Manavarya09/masyv-enhance/blob/main/LICENSE) [Source 2](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT code, separately sourced Real-ESRGAN weights and input asset rights have distinct scopes.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local compute, downloads and disk are the costs of the scoped path. No required hosted generation service is documented.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)

### Limitations

Upscaling may invent subtle detail. Compare output formats and coverage of transparency and fine strokes. [Source 1](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Manavarya09/masyv-enhance)
- [Documentation](https://github.com/Manavarya09/masyv-enhance/blob/main/README.md)

## AI Image to Vector Redesign

Vector graphics, illustration & textures · Images & design · Creative publishing & presentation

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Use a model-assisted layout reconstruction workflow to turn a low-resolution reference into reviewable editable artwork.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/LICENSE)
- **Creative results · documented:** The author supplies a before-and-after example and file deliverables. The comparison illustrates the workflow without independently verifying layout fidelity or editable text in every exported file. [Source](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The software grant does not establish rights to copied designs, fonts, model output or supplied illustrations. Model host and export dependencies can carry separate compute or service costs. [Source](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)

Automated visual redesign may change typography, spacing or semantic labels. Review visual matches and source object editability independently. Source and documentation review.

### How it uses AI

The documented agent workflow rebuilds the image’s typography and design elements into editable SVG instead of mechanically vectorizing each pixel. It separates design reconstruction and format export stages. [Source](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)

### Introduction

The documented agent workflow rebuilds the image’s typography and design elements into editable SVG instead of mechanically vectorizing each pixel. It separates design reconstruction and format export stages. [Source 1](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)

### What it is good for

Use a model-assisted layout reconstruction workflow to turn a low-resolution reference into reviewable editable artwork. [Source 1](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)

### Demo & examples

The author supplies a before-and-after example and file deliverables. The comparison illustrates the workflow without independently verifying layout fidelity or editable text in every exported file. [Source 1](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)

1. Review the project’s documented agent setup and scripts in the intended work folder.
2. Choose a compatible model host with access to rights-cleared reference assets.
3. Check the renderer and font dependencies for the formats you need.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)

1. Start with a simple owned raster concept and identify editable text and shapes.
2. Review the SVG source for actual editable objects and compare the image to the draft.
3. Verify the PDF and PNG export against the editable source.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)

- **Hardware:** The role is primarily model-guided design with local export. Hardware requirements depend on the chosen inference and render stack.
- **Software:** The project provides an agent skill with documented design and export stages. Confirm host, font and rendering dependencies for the selected route.
- **Platforms:** The scoped workflow uses a compatible agent and SVG/PDF tools. OS-specific application packages are not established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/LICENSE) [Source 2](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)

- **Code:** MIT
- **Weights:** The software grant does not establish rights to copied designs, fonts, model output or supplied illustrations.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Model host and export dependencies can carry separate compute or service costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)

### Limitations

Automated visual redesign may change typography, spacing or semantic labels. Review visual matches and source object editability independently. [Source 1](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/hxr223/ai-image-to-vector-redesign)
- [Documentation](https://github.com/hxr223/ai-image-to-vector-redesign/blob/main/README.md)

## rembg for R

Images & design · Photography, restoration & color · VFX, compositing & relighting

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Make transparent image cutouts inside an R-based publishing or compositing pipeline.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read the complete CRAN MIT template incorporated by the published package DESCRIPTION, together with the repository YEAR and COPYRIGHT HOLDER declaration. Archived both the full effective grant and its binding. [Source](https://github.com/cornball-ai/rembg/blob/main/LICENSE) [Source](https://cran.r-project.org/web/licenses/MIT)
- **Creative results · documented:** The publisher shows a simple photo-to-cutout example and an ISNet session for batch use. These are documented routes for evaluating output in your own notebook. [Source](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source](https://cran.r-project.org/web/licenses/MIT) [Source](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source](https://cran.r-project.org/web/licenses/MIT) [Source](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The R package’s MIT grant is incorporated using the CRAN template and repository notice. Each selected segmentation checkpoint has its own terms, especially model families with commercial conditions. Local processing requires the runtime and model downloads. A local CPU path does not need a hosted inference account. [Source](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source](https://cran.r-project.org/web/licenses/MIT) [Source](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)

Verify how alpha and edges behave on your actual images. Alternate supported models and commercial permissions are separate decisions. Source and documentation review.

### How it uses AI

The R package runs pre-trained foreground segmentation models through ONNX Runtime, produces alpha and can composite it into an RGBA cutout. It can reuse a model session across images. [Source](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source](https://cran.r-project.org/web/licenses/MIT) [Source](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)

### Introduction

The R package runs pre-trained foreground segmentation models through ONNX Runtime, produces alpha and can composite it into an RGBA cutout. It can reuse a model session across images. [Source 1](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source 2](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source 3](https://cran.r-project.org/web/licenses/MIT) [Source 4](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)

### What it is good for

Make transparent image cutouts inside an R-based publishing or compositing pipeline. [Source 1](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source 2](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source 3](https://cran.r-project.org/web/licenses/MIT) [Source 4](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)

### Demo & examples

The publisher shows a simple photo-to-cutout example and an ISNet session for batch use. These are documented routes for evaluating output in your own notebook. [Source 1](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source 2](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source 3](https://cran.r-project.org/web/licenses/MIT) [Source 4](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source 2](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source 3](https://cran.r-project.org/web/licenses/MIT) [Source 4](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)

1. Use the current R distribution and the source’s onnxr dependency setup.
2. Install its ONNX Runtime through the documented CPU route, then add the package from the linked registry or reviewed source.
3. Choose one supported checkpoint.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source 2](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source 3](https://cran.r-project.org/web/licenses/MIT) [Source 4](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)

1. Load a rights-cleared sample and export a transparent PNG.
2. Check fine edges or semi-transparent materials before adding an optional refinement step.
3. Reuse the same documented session across a small checked batch.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source 2](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source 3](https://cran.r-project.org/web/licenses/MIT) [Source 4](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)

- **Hardware:** The upstream source describes an approximately 35 MB CPU runtime download. Checkpoint and device support determine the larger resource footprint.
- **Software:** R, onnxr/ONNX Runtime and the selected model. The project documents a separate CUDA route where a compatible runtime build is available.
- **Platforms:** R workflow with distinct CPU and CUDA runtime options. Target-OS packaging and CUDA parity were not independently verified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/cornball-ai/rembg/blob/main/LICENSE) [Source 2](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source 3](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source 4](https://cran.r-project.org/web/licenses/MIT) [Source 5](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)

- **Code:** MIT
- **Weights:** The R package’s MIT grant is incorporated using the CRAN template and repository notice. Each selected segmentation checkpoint has its own terms, especially model families with commercial conditions.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local processing requires the runtime and model downloads. A local CPU path does not need a hosted inference account.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source 2](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source 3](https://cran.r-project.org/web/licenses/MIT) [Source 4](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)

### Limitations

Verify how alpha and edges behave on your actual images. Alternate supported models and commercial permissions are separate decisions. [Source 1](https://github.com/cornball-ai/rembg/blob/main/README.md) [Source 2](https://cran.csail.mit.edu/web/packages/rembg/index.html) [Source 3](https://cran.r-project.org/web/licenses/MIT) [Source 4](https://raw.githubusercontent.com/cornball-ai/rembg/main/DESCRIPTION)

### Get the tool

- [Repository](https://github.com/cornball-ai/rembg)
- [Documentation](https://github.com/cornball-ai/rembg/blob/main/README.md)

## Mixey

Audio, music & voice · Performance, projection & stage media · Games & production pipelines · Spatial audio & volumetric media

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prepare a local rehearsal mix with cleaner microphone audio and distinct monitoring and stream routes.

Evidence checked: 2026-11-29. No local execution implied.

Why Experimental: The source explicitly calls the project early development, with release installers and real Linux desktop testing unfinished. https://github.com/Mica-Technologies/Mixey/blob/main/README.md

- **Open-source software license · verified:** Read all GPLv3 clauses and application directions. The full text retains the grant and redistribution requirements. Formatting and the concluding tutorial URL differ from the SPDX reference. [Source](https://github.com/Mica-Technologies/Mixey/blob/main/LICENSE)
- **Creative results · documented:** The source gives Windows operation and per-channel routing examples. It calls Linux routing code untested on a real desktop and lists installers as pending. [Source](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The GPL code grant is separate from RNNoise components, virtual drivers and any media routed through it. The scoped suppression runs locally. Optional third-party drivers and audio hardware have separate availability and cost. [Source](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)

Review voice artifacts and output routing independently. Installation packaging and platform validation are still in progress. Source and documentation review.

### How it uses AI

The mixer uses RNNoise for model-assisted microphone noise suppression alongside separate routing, gating and surround-monitoring controls. The release state varies by feature and platform. [Source](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)

### Introduction

The mixer uses RNNoise for model-assisted microphone noise suppression alongside separate routing, gating and surround-monitoring controls. The release state varies by feature and platform. [Source 1](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)

### What it is good for

Prepare a local rehearsal mix with cleaner microphone audio and distinct monitoring and stream routes. [Source 1](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)

### Demo & examples

The source gives Windows operation and per-channel routing examples. It calls Linux routing code untested on a real desktop and lists installers as pending. [Source 1](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)

1. Review the checked-out source and documented Windows build requirements.
2. Configure local audio devices or the documented optional third-party virtual cable.
3. Start with a throwaway preset before testing RNNoise.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)

1. Monitor one microphone channel and compare suppression on and off against a recorded sample.
2. Balance other inputs separately and confirm the distinction between personal and output mixes.
3. Check the actual volume and routing before using it on a stream.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)

- **Hardware:** No universal RAM, VRAM or CPU floor was established. Audio route and backend matter more than an assumed GPU.
- **Software:** The desktop app source route lists Node.js 24 and pnpm with the project build tools. Linux PipeWire support is documented as awaiting real-desktop testing.
- **Platforms:** Windows reference route. Linux code is present with limitations cited by the maintainer. Other OSes were unverified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Mica-Technologies/Mixey/blob/main/LICENSE) [Source 2](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)

- **Code:** GPL-3.0
- **Weights:** The GPL code grant is separate from RNNoise components, virtual drivers and any media routed through it.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The scoped suppression runs locally. Optional third-party drivers and audio hardware have separate availability and cost.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)

### Limitations

Review voice artifacts and output routing independently. Installation packaging and platform validation are still in progress. [Source 1](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Mica-Technologies/Mixey)
- [Documentation](https://github.com/Mica-Technologies/Mixey/blob/main/README.md)

## Hany Studio

Editing, captions & post-production · Video, animation & film · Performance, projection & stage media · Typography, fonts & layout

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Turn a single documented spoken take into a preview with timed captions, cuts and animated graphics.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read the copyright, full MIT grant, preservation condition and disclaimers. The notice adds the clarifying words of the software to the standard reference and adds no restriction. [Source](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/LICENSE)
- **Creative results · documented:** The source describes setup checks, beat mapping and caption examples. It provides a documented workflow while leaving output polish and timing to a human finishing pass. [Source](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT covers the workflow software. The selected models, agent service, fonts and reference clips have independent terms. Playback and render use local resources. Optional provider requests and assets may add costs. [Source](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)

Inspect any media fetched by the workflow, and check captions and motion before authorizing a release. Source and documentation review.

### How it uses AI

The workflow combines word timings from Whisper/stable-ts with an external model agent’s planning and editing. It retains an edit brief and renders a preview before final encoding. [Source](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)

### Introduction

The workflow combines word timings from Whisper/stable-ts with an external model agent’s planning and editing. It retains an edit brief and renders a preview before final encoding. [Source 1](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)

### What it is good for

Turn a single documented spoken take into a preview with timed captions, cuts and animated graphics. [Source 1](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)

### Demo & examples

The source describes setup checks, beat mapping and caption examples. It provides a documented workflow while leaving output polish and timing to a human finishing pass. [Source 1](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)

1. Use the actual upstream checkout and review the setup helper for your platform.
2. Prepare Node.js 22+, Python 3.10+, FFmpeg and the documented Whisper environment.
3. Configure the supported agent account after checking its source-media handling and cost.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)

1. Import one rights-cleared spoken take and check its transcript and timing.
2. Review edits and motion choices in the brief before generating a preview.
3. Compare graphics timing and caption appearance before exporting.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)

- **Hardware:** The author cites around 2.5 GB for its optional Python/Whisper environment. No measured universal GPU or RAM minimum was found.
- **Software:** Node.js 22+, Git, Python 3.10+, Whisper/stable-ts and FFmpeg in the scoped flow. Claude Code usage requires its own authorized setup.
- **Platforms:** The setup documents Windows and macOS package-manager routes. Other OS support should be checked for the chosen dependencies.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/LICENSE) [Source 2](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT covers the workflow software. The selected models, agent service, fonts and reference clips have independent terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Playback and render use local resources. Optional provider requests and assets may add costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)

### Limitations

Inspect any media fetched by the workflow, and check captions and motion before authorizing a release. [Source 1](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/MohamedHany17m8/Hany-Studio)
- [Documentation](https://github.com/MohamedHany17m8/Hany-Studio/blob/main/README.md)

## Slopbox

WebXR, VR & AR · Games & production pipelines · 3D, reconstruction & assets · Browser tools & web media

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a small first-person scene and review a model-authored world with scripts and a controlled browser preview.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read the whole source license. Copyright wording and punctuation are localized, while the permission grant, notice and liability terms match the complete MIT reference. [Source](https://github.com/christianKossmann2741/slopbox/blob/main/LICENSE)
- **Creative results · documented:** The developer documents a browser world, VR companion path and voice setup. Current author testing was on macOS and Chrome. [Source](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/christianKossmann2741/slopbox/releases/tag/v0.1.0-beta)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT governs app code. Model service terms, speech weights and reusable world assets require separate review. Local preview has device compute costs. The provider you configure and optional speech model add their own access and download requirements. [Source](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)

Worlds can include executable browser scripts. Review their source and permissions in a local, private rehearsal before sharing them. Source and documentation review.

### How it uses AI

A configured model agent writes a world from a description. The local browser environment renders it and supports spatial interactions. An optional voice route uses whisper.cpp with a separately downloaded model. [Source](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)

### Introduction

A configured model agent writes a world from a description. The local browser environment renders it and supports spatial interactions. An optional voice route uses whisper.cpp with a separately downloaded model. [Source 1](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)

### What it is good for

Prototype a small first-person scene and review a model-authored world with scripts and a controlled browser preview. [Source 1](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)

### Demo & examples

The developer documents a browser world, VR companion path and voice setup. Current author testing was on macOS and Chrome. [Source 1](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)

1. Prepare the source’s Node.js 22+ desktop environment and reviewed dependencies.
2. Configure a permitted model route before requesting generative changes.
3. For the optional voice/VR route, follow the separate documented same-network and speech setup.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)

1. Describe a small non-sensitive scene and inspect the generated world files.
2. Preview the world locally and compare movement or interaction to the brief.
3. Review scripts and generated assets before importing or sharing another world.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)

- **Hardware:** The source cites a roughly 550 MB speech model only for the optional voice route. Device requirements and VR performance elsewhere were not verified.
- **Software:** Node 22+, browser, selected model route, with whisper.cpp and other tools separately required for optional speech/VR.
- **Platforms:** macOS and Chrome are documented author-tested. Other confirmed native platforms and headsets were not established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/christianKossmann2741/slopbox/blob/main/LICENSE) [Source 2](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT governs app code. Model service terms, speech weights and reusable world assets require separate review.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local preview has device compute costs. The provider you configure and optional speech model add their own access and download requirements.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)

### Limitations

Worlds can include executable browser scripts. Review their source and permissions in a local, private rehearsal before sharing them. [Source 1](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/christianKossmann2741/slopbox)
- [Documentation](https://github.com/christianKossmann2741/slopbox/blob/main/README.md)

## AppExplainer

Creative learning & authoring · Video, animation & film · Browser tools & web media · Editing, captions & post-production

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Record a brief, reproducible interaction with a web app and assemble it as a narrated tutorial clip.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Mohanmohan321/AppExplainer/blob/main/LICENSE)
- **Creative results · documented:** The source documents recording flow, quality checks and a final MP4 validation step. The quality of narration and completeness of a particular demonstration still need review. [Source](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT code grant does not cover the web app’s content and branding or optional model and speech-service rights. Local capture and encoding incur local compute costs. Optional network speech and agent backends have separate terms. [Source](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)

Retain permission to record the site and scrub account data. Check automated cursor and caption timing against the actual UI. Source and documentation review.

### How it uses AI

An AI-agent workflow plans and records step-by-step interactions and captions using the project’s automation and render scripts. The output is built from real captures, overlays and timings. [Source](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)

### Introduction

An AI-agent workflow plans and records step-by-step interactions and captions using the project’s automation and render scripts. The output is built from real captures, overlays and timings. [Source 1](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)

### What it is good for

Record a brief, reproducible interaction with a web app and assemble it as a narrated tutorial clip. [Source 1](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)

### Demo & examples

The source documents recording flow, quality checks and a final MP4 validation step. The quality of narration and completeness of a particular demonstration still need review. [Source 1](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)

1. Review the documented skill and its Python/browser prerequisites.
2. Prepare Python 3.9+, Playwright Chromium and FFmpeg. Use optional narration only after checking its service terms.
3. Use a permitted test site and clean account.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)

1. Plan a short walkthrough and record the exact flows you intend to show.
2. Check captured labels and timing against the live app.
3. Review caption files and the finished MP4 before sharing.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)

- **Hardware:** The guide specifies software dependencies, with no universal hardware minimum. Render time depends on duration, resolution and browser workload.
- **Software:** Python 3.9+, Playwright Chromium and FFmpeg. Optional edge-tts requires network access and burned-in captions need the stated FFmpeg support.
- **Platforms:** A Python and Chromium workflow is documented. System-level packages and the chosen narration route vary by platform.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Mohanmohan321/AppExplainer/blob/main/LICENSE) [Source 2](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)

- **Code:** MIT
- **Weights:** The MIT code grant does not cover the web app’s content and branding or optional model and speech-service rights.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local capture and encoding incur local compute costs. Optional network speech and agent backends have separate terms.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)

### Limitations

Retain permission to record the site and scrub account data. Check automated cursor and caption timing against the actual UI. [Source 1](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Mohanmohan321/AppExplainer)
- [Documentation](https://github.com/Mohanmohan321/AppExplainer/blob/main/README.md)

## Fusion Design

Vector graphics, illustration & textures · Typography, fonts & layout · Creative publishing & presentation · Node-based motion graphics and procedural handoffs

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a locally generated editable visual-design draft, then inspect the workbench’s structured layout.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read all operative Apache 2.0 sections. The source lists its contributor copyright after the terms, omits the stock application appendix and includes two grammatical extra articles without changing the requirements. [Source](https://github.com/dahai80/fusion-design/blob/main/LICENSE)
- **Creative results · documented:** The authors describe a local-browser workbench and publish build/evaluation status with a specific regression fix. That provides useful implementation evidence for review without local reproduction. [Source](https://github.com/dahai80/fusion-design/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/dahai80/fusion-design/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/dahai80/fusion-design/releases/tag/v0.1.34)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The reviewed Apache software text includes source notices. Model weights, host components, fonts and visual references have separate scopes. The documented local workbench uses on-device resources. Its stated configuration avoids a cloud model route. [Source](https://github.com/dahai80/fusion-design/blob/main/README.md)

Current support and performance will vary across models. Check the exact local endpoint and layout render before relying on an export. Source and documentation review.

### How it uses AI

The project combines Rust design tooling with a local multimodal MLX adapter. It documents generating and editing design content using the same kernel through several host contexts. [Source](https://github.com/dahai80/fusion-design/blob/main/README.md)

### Introduction

The project combines Rust design tooling with a local multimodal MLX adapter. It documents generating and editing design content using the same kernel through several host contexts. [Source 1](https://github.com/dahai80/fusion-design/blob/main/README.md)

### What it is good for

Prototype a locally generated editable visual-design draft, then inspect the workbench’s structured layout. [Source 1](https://github.com/dahai80/fusion-design/blob/main/README.md)

### Demo & examples

The authors describe a local-browser workbench and publish build/evaluation status with a specific regression fix. That provides useful implementation evidence for review without local reproduction. [Source 1](https://github.com/dahai80/fusion-design/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/dahai80/fusion-design/blob/main/README.md)

1. Set up the project’s documented Rust workspace on Apple Silicon.
2. Build the scoped server/CLI and configure the independently installed local MLX inference route.
3. Use the project’s availability check before requesting a design.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/dahai80/fusion-design/blob/main/README.md)

1. Create a small design brief with a rights-cleared visual reference.
2. Verify the inference endpoint and inspect the proposed layout and text.
3. Compare the editable project against the brief before choosing an export or host integration.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/dahai80/fusion-design/blob/main/README.md)

- **Hardware:** Apple Silicon is the documented platform. The source distinguishes model loading from service readiness. The selected model sets memory and disk requirements.
- **Software:** Rust workspace, local fusion-mlx inference and relevant host dependencies. The optional browser workbench is served by the project’s Rust server.
- **Platforms:** macOS Apple Silicon is the reference setting. Web-hosted UI does not prove other platforms can run its local inference backend.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/dahai80/fusion-design/blob/main/LICENSE) [Source 2](https://github.com/dahai80/fusion-design/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** The reviewed Apache software text includes source notices. Model weights, host components, fonts and visual references have separate scopes.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The documented local workbench uses on-device resources. Its stated configuration avoids a cloud model route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/dahai80/fusion-design/blob/main/README.md)

### Limitations

Current support and performance will vary across models. Check the exact local endpoint and layout render before relying on an export. [Source 1](https://github.com/dahai80/fusion-design/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/dahai80/fusion-design)
- [Documentation](https://github.com/dahai80/fusion-design/blob/main/README.md)

## Exe Heavy Metal

Computational art & creative coding · Mobile, edge & on-device creation · Video, animation & film · Images & design

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Evaluate faster local image or short-video generation on the documented Apple Silicon runner with a fixed model and seed.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/LICENSE)
- **Creative results · documented:** The authors publish measured full-run comparisons and technical reports on selected model/device combinations. The recorded reference machine does not establish performance elsewhere. [Source](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/exe-ai-productions/exe-heavy-metal/releases/tag/v1088.1)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT code records upstream notices for ggml and stable-diffusion.cpp. Each generative checkpoint and any source media has separate terms. The scoped inference is local. Build, hardware, model downloads and storage are the costs. [Source](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)

Compare identical models and settings. Timings are author-measured for this environment and can change with GPUs, weights and graphics options. Source and documentation review.

### How it uses AI

The source contributes Metal kernels and related optimizations for the ggml path used by stable-diffusion.cpp. It changes how image and video inference operations run on Apple Silicon. [Source](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)

### Introduction

The source contributes Metal kernels and related optimizations for the ggml path used by stable-diffusion.cpp. It changes how image and video inference operations run on Apple Silicon. [Source 1](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)

### What it is good for

Evaluate faster local image or short-video generation on the documented Apple Silicon runner with a fixed model and seed. [Source 1](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)

### Demo & examples

The authors publish measured full-run comparisons and technical reports on selected model/device combinations. The recorded reference machine does not establish performance elsewhere. [Source 1](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)

1. Review the repository and submodules, then prepare CMake, Ninja and Apple clang on Apple Silicon.
2. Build the documented Metal-enabled CLI using the project directions.
3. Obtain an appropriately licensed checkpoint in a supported representation.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)

1. Choose a small repeatable image or short-video input.
2. Run the documented options for the selected model and retain its settings.
3. Compare output and timing with the same baseline configuration before estimating larger workloads.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)

- **Hardware:** The author reports measurements on an M2 Max with 64 GB unified memory and macOS 26.5.2. These are tested conditions. The source notes that feature support differs by Apple GPU family.
- **Software:** CMake, Ninja, Apple clang and the code’s Metal build. The reported model route supports F16 or Q8_0 weights and does not claim BF16 support.
- **Platforms:** Apple Silicon macOS is the scoped path. GPU-generation support on other operating systems was not established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/LICENSE) [Source 2](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)

- **Code:** MIT
- **Weights:** The MIT code records upstream notices for ggml and stable-diffusion.cpp. Each generative checkpoint and any source media has separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The scoped inference is local. Build, hardware, model downloads and storage are the costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)

### Limitations

Compare identical models and settings. Timings are author-measured for this environment and can change with GPUs, weights and graphics options. [Source 1](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/exe-ai-productions/exe-heavy-metal)
- [Documentation](https://github.com/exe-ai-productions/exe-heavy-metal/blob/main/README.md)

## Mesh Studio

3D, reconstruction & assets · VFX, compositing & relighting · Editing, captions & post-production · Node-based motion graphics and procedural handoffs

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Try a small, editable 3D concept and compare a model-assisted texture, shot or asset edit in the same project.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/CodeState01/mesh-studio/blob/main/LICENSE)
- **Creative results · documented:** The source describes portable and installed Windows packages, provider controls and editor captures. No independent comparison of the complete 3D-to-video route was obtained. [Source](https://github.com/CodeState01/mesh-studio/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/CodeState01/mesh-studio/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/CodeState01/mesh-studio/releases/tag/v0.4.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The open software grant covers the application. Models, hosts, referenced meshes and output assets retain separate terms. Local model routes need separate compute. Provider calls and external asset services may have fees. [Source](https://github.com/CodeState01/mesh-studio/blob/main/README.md)

Provider behavior and format parity can vary. Verify the exact selected creative output path and use a sample after configuration. Source and documentation review.

### How it uses AI

The desktop studio exposes modeling, timeline and asset operations to configured AI integrations and documents local and cloud provider choices. The actual generative step depends on the selected service or runner. [Source](https://github.com/CodeState01/mesh-studio/blob/main/README.md)

### Introduction

The desktop studio exposes modeling, timeline and asset operations to configured AI integrations and documents local and cloud provider choices. The actual generative step depends on the selected service or runner. [Source 1](https://github.com/CodeState01/mesh-studio/blob/main/README.md)

### What it is good for

Try a small, editable 3D concept and compare a model-assisted texture, shot or asset edit in the same project. [Source 1](https://github.com/CodeState01/mesh-studio/blob/main/README.md)

### Demo & examples

The source describes portable and installed Windows packages, provider controls and editor captures. No independent comparison of the complete 3D-to-video route was obtained. [Source 1](https://github.com/CodeState01/mesh-studio/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/CodeState01/mesh-studio/blob/main/README.md)

1. Review the publisher’s Windows installer or portable package and relevant setup notes.
2. Open a new project and inspect the editor before selecting one authorized model address.
3. Check source-model formats and export options for the scoped workflow.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/CodeState01/mesh-studio/blob/main/README.md)

1. Start with a simple owned mesh and a separate project copy.
2. Request one model-assisted asset or edit and inspect the result in context.
3. Keep the geometry, generated assets and preview exports independently reviewable.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/CodeState01/mesh-studio/blob/main/README.md)

- **Hardware:** The documented app package targets Windows. Local-model memory and GPU limits depend on the chosen model and runner.
- **Software:** Windows app or the documented Node development build. Provides configurable local-server and external-provider integrations.
- **Platforms:** Windows packages are explicitly documented. Other native distribution and accelerator routes were not verified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/CodeState01/mesh-studio/blob/main/LICENSE) [Source 2](https://github.com/CodeState01/mesh-studio/blob/main/README.md)

- **Code:** MIT
- **Weights:** The open software grant covers the application. Models, hosts, referenced meshes and output assets retain separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local model routes need separate compute. Provider calls and external asset services may have fees.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/CodeState01/mesh-studio/blob/main/README.md)

### Limitations

Provider behavior and format parity can vary. Verify the exact selected creative output path and use a sample after configuration. [Source 1](https://github.com/CodeState01/mesh-studio/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/CodeState01/mesh-studio)
- [Documentation](https://github.com/CodeState01/mesh-studio/blob/main/README.md)

## YourSelf

Avatars, digital humans & lip sync · Video, animation & film · Motion capture & character animation · Browser tools & web media

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a conversational portrait avatar from a consenting subject’s reference image, keeping preview and voice dependencies explicit.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/hBendelladj/Yourself/blob/main/LICENSE)
- **Creative results · documented:** The author describes controls for rig and teeth inspection and explains what the browser and the online speech service each handle. Independent avatar realism and dialog performance are unverified. [Source](https://github.com/hBendelladj/Yourself/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/hBendelladj/Yourself/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MIT app code is separate from MediaPipe assets, the hosted voice model and the portrait and voice rights. Visual processing is described as local. Microphone audio goes to the configured Gemini Live service for the AI conversation and may incur provider charges. [Source](https://github.com/hBendelladj/Yourself/blob/main/README.md)

Portrait consent, recording privacy and voice restrictions still need review. Facial motion quality and network latency vary by input and provider. Source and documentation review.

### How it uses AI

The browser builds an animated portrait using local MediaPipe Face Landmarker and rendering. Voice conversation goes through Gemini Live, while animation maps audio and expressions to the portrait rig. [Source](https://github.com/hBendelladj/Yourself/blob/main/README.md)

### Introduction

The browser builds an animated portrait using local MediaPipe Face Landmarker and rendering. Voice conversation goes through Gemini Live, while animation maps audio and expressions to the portrait rig. [Source 1](https://github.com/hBendelladj/Yourself/blob/main/README.md)

### What it is good for

Prototype a conversational portrait avatar from a consenting subject’s reference image, keeping preview and voice dependencies explicit. [Source 1](https://github.com/hBendelladj/Yourself/blob/main/README.md)

### Demo & examples

The author describes controls for rig and teeth inspection and explains what the browser and the online speech service each handle. Independent avatar realism and dialog performance are unverified. [Source 1](https://github.com/hBendelladj/Yourself/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/hBendelladj/Yourself/blob/main/README.md)

1. Use the reviewed Node project and fetch the documented runtime assets separately.
2. Start the local browser app and confirm WebGL 2 and Web Audio availability.
3. Authorize Gemini Live only when testing its voice route.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/hBendelladj/Yourself/blob/main/README.md)

1. Start with a rights-cleared portrait and inspect the face-landmarker alignment.
2. Try a short controlled utterance and compare mouth motion, blinks and timing.
3. Review what was sent to the voice provider before doing a longer conversation.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/hBendelladj/Yourself/blob/main/README.md)

- **Hardware:** The source lists browser graphics/audio requirements and a microphone. No universal GPU or memory minimum was verified.
- **Software:** Node dependency setup with browser WebGL 2 and Web Audio. Gemini Live is a separate requirement for conversational speech.
- **Platforms:** Modern desktop-browser route is documented. Native mobile or headset compatibility was not established.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/hBendelladj/Yourself/blob/main/LICENSE) [Source 2](https://github.com/hBendelladj/Yourself/blob/main/README.md)

- **Code:** MIT
- **Weights:** MIT app code is separate from MediaPipe assets, the hosted voice model and the portrait and voice rights.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Visual processing is described as local. Microphone audio goes to the configured Gemini Live service for the AI conversation and may incur provider charges.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/hBendelladj/Yourself/blob/main/README.md)

### Limitations

Portrait consent, recording privacy and voice restrictions still need review. Facial motion quality and network latency vary by input and provider. [Source 1](https://github.com/hBendelladj/Yourself/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/hBendelladj/Yourself)
- [Documentation](https://github.com/hBendelladj/Yourself/blob/main/README.md)

## Expo Launch Video

Mobile, edge & on-device creation · Video, animation & film · Editing, captions & post-production · Creative learning & authoring

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Record a short preview of a permitted React Native app from a real device for an app-store draft or teaching clip.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/LICENSE)
- **Creative results · documented:** The maintainers document a preview request and integration flow for a connected device. The documentation does not establish app-store acceptance or output quality. [Source](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Rudrasamadhiya/expo-launch-video/releases/tag/v0.1.2)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MIT tool does not cover the agent service, the captured app’s assets or third-party branding and media. The local capture route needs device and storage resources. Model-assisted steps can incur provider charges. [Source](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)

Check all recorded frames for sensitive notifications and user data. Video format and app-store rules remain outside the source’s quality check. Source and documentation review.

### How it uses AI

The tooling exposes scoped Expo application control through an MCP bridge, which a configured model agent uses to plan and record mobile interactions. The project ties captures to a video workflow. [Source](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)

### Introduction

The tooling exposes scoped Expo application control through an MCP bridge, which a configured model agent uses to plan and record mobile interactions. The project ties captures to a video workflow. [Source 1](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)

### What it is good for

Record a short preview of a permitted React Native app from a real device for an app-store draft or teaching clip. [Source 1](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)

### Demo & examples

The maintainers document a preview request and integration flow for a connected device. The documentation does not establish app-store acceptance or output quality. [Source 1](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)

1. In a permitted Expo project review the bridge and video package setup.
2. Prepare the documented recording route and connect a test-only app and supported model agent.
3. Confirm that only the intended demo app and data are visible.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)

1. Give the agent a small approved flow and record it in a sample account.
2. Compare the recorded interactions with the live app and remove any personal data.
3. Inspect final export timing, framing and captions before publication.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)

- **Hardware:** The workflow uses an Expo-capable phone or documented development environment. General compute or GPU requirements depend on the render and model configuration.
- **Software:** Expo, React Native bridge and view-shot dependencies, Node package tooling and a compatible model agent with the documented recording outputs.
- **Platforms:** Documented Expo mobile test-device flow. Supported target OS and recording features depend on the selected app, Expo version and tools.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/LICENSE) [Source 2](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)

- **Code:** MIT
- **Weights:** The MIT tool does not cover the agent service, the captured app’s assets or third-party branding and media.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The local capture route needs device and storage resources. Model-assisted steps can incur provider charges.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)

### Limitations

Check all recorded frames for sensitive notifications and user data. Video format and app-store rules remain outside the source’s quality check. [Source 1](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Rudrasamadhiya/expo-launch-video)
- [Documentation](https://github.com/Rudrasamadhiya/expo-launch-video/blob/main/README.md)

## VideoTool

Mobile, edge & on-device creation · Video, animation & film · Editing, captions & post-production

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Interpolate a short video on an Android device for a smoother frame rate or a slow-motion edit.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Reviewed all GPLv3 clauses and the concluding application instructions. The README explicitly grants GPL-3.0-or-later. The native RIFE wrapper has separately archived MIT terms. [Source](https://github.com/di-dk/VideoTool/blob/main/LICENSE)
- **Creative results · documented:** The documentation describes doubled frame rate and fixed 60 or 120 fps output, with optional two-pass stabilization. It does not supply a controlled quality comparison for difficult motion. [Source](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The root project declares GPL-3.0-or-later. The native RIFE wrapper has a separate MIT notice, and the bundled RIFE checkpoint has its own provenance. Processing takes place on the device. The documented workflow uses local compute and storage. [Source](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)

The author documents a 1080p RIFE ceiling and an 8-bit H.264/AAC output with HDR reduced to SDR. The segment boundaries can produce visible motion jumps. Source and documentation review.

### How it uses AI

The optional native RIFE v4.6 engine synthesizes intermediate frames through Vulkan. The documented FFmpeg fallback uses a different interpolation algorithm on the CPU. [Source](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)

### Introduction

The optional native RIFE v4.6 engine synthesizes intermediate frames through Vulkan. The documented FFmpeg fallback uses a different interpolation algorithm on the CPU. [Source 1](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source 3](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)

### What it is good for

Interpolate a short video on an Android device for a smoother frame rate or a slow-motion edit. [Source 1](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source 3](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)

### Demo & examples

The documentation describes doubled frame rate and fixed 60 or 120 fps output, with optional two-pass stabilization. It does not supply a controlled quality comparison for difficult motion. [Source 1](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source 3](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source 3](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)

1. Use the documented arm64 Android build for Android 10 or newer.
2. For a source build, assemble the pinned Android toolchain and the FFmpeg and RIFE native binaries as documented.
3. Verify the selected device exposes Vulkan before relying on the RIFE route.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source 3](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)

1. Import a short, rights-cleared clip with a visible moving edge.
2. Select Smooth & Stabilize, choose a target frame rate and confirm which interpolation engine is active.
3. Compare fast movement and segment joins against the source before editing or delivering the export.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source 3](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)

- **Hardware:** An arm64 Android device with a Vulkan-capable GPU is required for RIFE. A specific RAM minimum is not documented.
- **Software:** Android 10 or newer. The source build documents JDK 17, SDK platform 35, NDK r27 and CMake 3.22.
- **Platforms:** The documented APK target is Android arm64. The CPU fallback and Vulkan model have different behavior.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/di-dk/VideoTool/blob/main/LICENSE) [Source 2](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source 3](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source 4](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)

- **Code:** GPL-3.0-or-later
- **Weights:** The root project declares GPL-3.0-or-later. The native RIFE wrapper has a separate MIT notice, and the bundled RIFE checkpoint has its own provenance.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Processing takes place on the device. The documented workflow uses local compute and storage.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source 3](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)

### Limitations

The author documents a 1080p RIFE ceiling and an 8-bit H.264/AAC output with HDR reduced to SDR. The segment boundaries can produce visible motion jumps. [Source 1](https://github.com/di-dk/VideoTool/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/native/rife/LICENSE-rife-ncnn-vulkan) [Source 3](https://raw.githubusercontent.com/di-dk/VideoTool/refs/heads/main/app/build.gradle.kts)

### Get the tool

- [Repository](https://github.com/di-dk/VideoTool)
- [Documentation](https://github.com/di-dk/VideoTool/blob/main/README.md)

## Uncut

Editing, captions & post-production · Video, animation & film · Accessible live captions and signed media

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Cut a short interview from locally transcribed speech and hand off the rough cut as FCPXML.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/blazejkustra/uncut/blob/main/LICENSE)
- **Creative results · documented:** The author documents transcript editing, range locks and FCPXML mapping. The export lists effects and timeline constructs that cannot be transferred. [Source](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source](https://uncut.video/) [Source](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source](https://uncut.video/) [Source](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/blazejkustra/uncut/releases/tag/v0.0.6)
- **Independent use · documented:** A user describes editing with the agent and preview in v0.0.5, and reports performance degradation over longer sessions. Independent verification of the scoped FCPXML handoff remains open. [Source](https://github.com/blazejkustra/uncut/issues/215)
- **Models, services and costs · documented:** The code is MIT. Whisper model terms, FFmpeg and bundled notices, and optional hosted agent and generator terms are separate. Local transcription uses device compute. An agent can consume a signed-in plan allowance or API usage, and optional media generation has provider-specific pricing. [Source](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source](https://uncut.video/) [Source](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES)

Review expected agent data handling before sharing project content. FCPXML omits some effects, keyframes and speed changes. EDL has a narrower single-track mapping. Source and documentation review. An active v0.0.5 report describes timeline stutter during longer sessions. The maintainer acknowledged it. Its applicability to recent builds remains unverified.

### How it uses AI

Uncut indexes speech with whisper.cpp for word-aligned timeline edits. Its model-assisted editing path uses a signed-in Claude Code or Codex session to plan and propose changes. [Source](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source](https://uncut.video/) [Source](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES)

### Introduction

Uncut indexes speech with whisper.cpp for word-aligned timeline edits. Its model-assisted editing path uses a signed-in Claude Code or Codex session to plan and propose changes. [Source 1](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source 2](https://uncut.video/) [Source 3](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES)

### What it is good for

Cut a short interview from locally transcribed speech and hand off the rough cut as FCPXML. [Source 1](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source 2](https://uncut.video/) [Source 3](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES)

### Demo & examples

The author documents transcript editing, range locks and FCPXML mapping. The export lists effects and timeline constructs that cannot be transferred. [Source 1](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source 2](https://uncut.video/) [Source 3](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source 2](https://uncut.video/) [Source 3](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES)

1. Choose the signed arm64 release on a supported Apple Silicon Mac.
2. Review the included whisper.cpp and FFmpeg tools and the initial transcription model download.
3. Follow the documented Claude Code or Codex account setup for model-assisted edits.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source 2](https://uncut.video/) [Source 3](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES)

1. Import a short interview and transcribe its speaking track.
2. Use the transcript to remove a pause, then lock one range and verify the edit against the recorded speech.
3. Export FCPXML and inspect the receiving editor's timeline for omissions before conforming the cut.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source 2](https://uncut.video/) [Source 3](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES)

- **Hardware:** Apple Silicon is documented for the desktop app. The project gives no single RAM minimum for transcription and optional agent workflows.
- **Software:** macOS 13 or later. A source build also documents Node 24, pnpm, Rust and its media binaries. Claude Code or Codex sign-in applies to the agent path.
- **Platforms:** Desktop editing is documented for Apple Silicon macOS. The separately documented Linux server is a paired backend.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/blazejkustra/uncut/blob/main/LICENSE) [Source 2](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source 3](https://uncut.video/) [Source 4](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES)

- **Code:** MIT
- **Weights:** The code is MIT. Whisper model terms, FFmpeg and bundled notices, and optional hosted agent and generator terms are separate.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local transcription uses device compute. An agent can consume a signed-in plan allowance or API usage, and optional media generation has provider-specific pricing.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source 2](https://uncut.video/) [Source 3](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES)

### Limitations

Review expected agent data handling before sharing project content. FCPXML omits some effects, keyframes and speed changes. EDL has a narrower single-track mapping. An active v0.0.5 report describes timeline stutter during longer sessions. The maintainer acknowledged it. Its applicability to recent builds remains unverified. [Source 1](https://github.com/blazejkustra/uncut/blob/main/README.md) [Source 2](https://uncut.video/) [Source 3](https://raw.githubusercontent.com/blazejkustra/uncut/refs/heads/main/THIRD_PARTY_NOTICES) [Source 4](https://github.com/blazejkustra/uncut/issues/215)

### Get the tool

- [Repository](https://github.com/blazejkustra/uncut)
- [Documentation](https://github.com/blazejkustra/uncut/blob/main/README.md)

## Formnaro CAD

3D, reconstruction & assets · 3D printing & generative CAD · Semantic scene graphs and reusable 3D objects

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Use an optional CAD assistant to draft and verify a circular hole pattern in a duplicate part.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/andyy909/Formnaro-cad/blob/main/LICENSE.txt)
- **Creative results · documented:** The developer documents an eight-sleeve exercise with through-bores, a replay recording and a separate original provider test. The published exercise concerns one geometry task. [Source](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source](https://formnaro.de/en/ai/) [Source](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source](https://formnaro.de/en/ai/) [Source](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/andyy909/Formnaro-cad/releases/tag/v0.157.0-r2)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The project's own source is MIT. The full notices describe separate kernel and library terms. The optional provider controls model and service rights. Local modeling and the replay exercise use device compute. Model requests depend on the chosen account. The published provider exercise is a dated cost example. [Source](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source](https://formnaro.de/en/ai/) [Source](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)

An author benchmark or replay does not establish accuracy on arbitrary CAD parts. Confirm dimensions, solid validity and export requirements for the specific part. Source and documentation review.

### How it uses AI

The CAD assistant sends scoped geometry context to a configured model, displays the structured edit as a preview and applies it only after approval. A local practice mode replays an authored plan. [Source](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source](https://formnaro.de/en/ai/) [Source](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)

### Introduction

The CAD assistant sends scoped geometry context to a configured model, displays the structured edit as a preview and applies it only after approval. A local practice mode replays an authored plan. [Source 1](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source 2](https://formnaro.de/en/ai/) [Source 3](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source 4](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)

### What it is good for

Use an optional CAD assistant to draft and verify a circular hole pattern in a duplicate part. [Source 1](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source 2](https://formnaro.de/en/ai/) [Source 3](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source 4](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)

### Demo & examples

The developer documents an eight-sleeve exercise with through-bores, a replay recording and a separate original provider test. The published exercise concerns one geometry task. [Source 1](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source 2](https://formnaro.de/en/ai/) [Source 3](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source 4](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source 2](https://formnaro.de/en/ai/) [Source 3](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source 4](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)

1. Extract the current Windows x64 portable release into a writable directory.
2. Open the included launcher and find the AI connection settings.
3. Choose the local practice exercise or configure one supported provider for a fresh model-assisted edit.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source 2](https://formnaro.de/en/ai/) [Source 3](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source 4](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)

1. Make a duplicate of a simple test part and record its current dimensions.
2. Ask the assistant for a hole pattern or try the documented local exercise. Inspect the resulting features and preview before approval.
3. Measure hole count, diameters and center spacing. Validate any exchanged mesh or STEP file in the target CAD or fabrication workflow.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source 2](https://formnaro.de/en/ai/) [Source 3](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source 4](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)

- **Hardware:** The author documents a Windows x64 portable build and bundled kernel. No universal RAM or GPU minimum for the AI path was established.
- **Software:** Windows x64. The portable build packages the documented FreeCAD and Python components. Model use needs the selected provider or external client.
- **Platforms:** The scoped editing workflow is the Windows desktop app. The tablet companion and separate platform-specific demos need their own review.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/andyy909/Formnaro-cad/blob/main/LICENSE.txt) [Source 2](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source 3](https://formnaro.de/en/ai/) [Source 4](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source 5](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)

- **Code:** MIT
- **Weights:** The project's own source is MIT. The full notices describe separate kernel and library terms. The optional provider controls model and service rights.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local modeling and the replay exercise use device compute. Model requests depend on the chosen account. The published provider exercise is a dated cost example.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source 2](https://formnaro.de/en/ai/) [Source 3](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source 4](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)

### Limitations

An author benchmark or replay does not establish accuracy on arbitrary CAD parts. Confirm dimensions, solid validity and export requirements for the specific part. [Source 1](https://github.com/andyy909/Formnaro-cad/blob/main/README.md) [Source 2](https://formnaro.de/en/ai/) [Source 3](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/docs/demos/muster-100.md) [Source 4](https://raw.githubusercontent.com/andyy909/Formnaro-cad/refs/heads/main/THIRD-PARTY-LICENSES.txt)

### Get the tool

- [Repository](https://github.com/andyy909/Formnaro-cad)
- [Documentation](https://github.com/andyy909/Formnaro-cad/blob/main/README.md)

## Lumagen

Computational art & creative coding · Browser tools & web media · Node-based motion graphics and procedural handoffs · Interactive, immersive & live media

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Generate and tune a small WebGPU visual sketch and export it as a shareable browser scene.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ajendras/lumagen/blob/main/LICENSE)
- **Creative results · documented:** The maintainer documents live uniform edits, audio-driven controls and single-file HTML export. The published preview shows the editor design and scoped workflow. [Source](https://github.com/ajendras/lumagen/blob/main/README.md) [Source](https://ajendras.github.io/lumagen/)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/ajendras/lumagen/blob/main/README.md) [Source](https://ajendras.github.io/lumagen/)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/ajendras/lumagen/releases/tag/v0.6.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The editor code is MIT. Llama model weights have separate terms. Review any audio and imagery used in a published scene. The documented local path uses download space and local compute. A cloud service is not required for the scoped route. [Source](https://github.com/ajendras/lumagen/blob/main/README.md) [Source](https://ajendras.github.io/lumagen/)

Generated WGSL can still fail or slow down a device. Test the exported shader and controls on the actual presentation hardware. Source and documentation review.

### How it uses AI

A local Ollama model turns a natural-language prompt into WGSL and named controls. The editor analyzes shader structure before compilation and includes a deterministic fallback. [Source](https://github.com/ajendras/lumagen/blob/main/README.md) [Source](https://ajendras.github.io/lumagen/)

### Introduction

A local Ollama model turns a natural-language prompt into WGSL and named controls. The editor analyzes shader structure before compilation and includes a deterministic fallback. [Source 1](https://github.com/ajendras/lumagen/blob/main/README.md) [Source 2](https://ajendras.github.io/lumagen/)

### What it is good for

Generate and tune a small WebGPU visual sketch and export it as a shareable browser scene. [Source 1](https://github.com/ajendras/lumagen/blob/main/README.md) [Source 2](https://ajendras.github.io/lumagen/)

### Demo & examples

The maintainer documents live uniform edits, audio-driven controls and single-file HTML export. The published preview shows the editor design and scoped workflow. [Source 1](https://github.com/ajendras/lumagen/blob/main/README.md) [Source 2](https://ajendras.github.io/lumagen/)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/ajendras/lumagen/blob/main/README.md) [Source 2](https://ajendras.github.io/lumagen/)

1. Use the documented Node 18+ project and a WebGPU-enabled browser.
2. Choose the maintainer's local Ollama and Llama 3.2 route if testing model-generated scenes.
3. Open the local development editor and start with a minimal scene.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/ajendras/lumagen/blob/main/README.md) [Source 2](https://ajendras.github.io/lumagen/)

1. Ask for one geometric shape whose color changes over time.
2. Check shader diagnostics and adjust one exposed uniform. Test with a known audio track if using audio reactivity.
3. Export the HTML and reopen it in the destination browser to check rendering and performance.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/ajendras/lumagen/blob/main/README.md) [Source 2](https://ajendras.github.io/lumagen/)

- **Hardware:** A WebGPU-capable device and compatible browser are needed for the rendering path. Ollama models have their own memory needs.
- **Software:** Node.js 18+, a supported WebGPU browser and optional local Ollama with a compatible model. The source lists Chrome or Edge 113+.
- **Platforms:** Browser editor and single-file export on WebGPU-capable hosts. The source does not document a universal mobile GPU compatibility matrix.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/ajendras/lumagen/blob/main/LICENSE) [Source 2](https://github.com/ajendras/lumagen/blob/main/README.md) [Source 3](https://ajendras.github.io/lumagen/)

- **Code:** MIT
- **Weights:** The editor code is MIT. Llama model weights have separate terms. Review any audio and imagery used in a published scene.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The documented local path uses download space and local compute. A cloud service is not required for the scoped route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/ajendras/lumagen/blob/main/README.md) [Source 2](https://ajendras.github.io/lumagen/)

### Limitations

Generated WGSL can still fail or slow down a device. Test the exported shader and controls on the actual presentation hardware. [Source 1](https://github.com/ajendras/lumagen/blob/main/README.md) [Source 2](https://ajendras.github.io/lumagen/)

### Get the tool

- [Repository](https://github.com/ajendras/lumagen)
- [Documentation](https://github.com/ajendras/lumagen/blob/main/README.md)

## 3D Mesh Editor

3D, reconstruction & assets · 3D printing & generative CAD · Games & production pipelines · Semantic scene graphs and reusable 3D objects

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a terrain mesh with an assistant and refine the geometry and materials manually before export.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/peer2p/mesheditor/blob/main/LICENSE)
- **Creative results · documented:** The README documents the modeling tool schemas, a terrain example and a multi-turn agent panel. It lists a browser component and desktop builds. [Source](https://github.com/peer2p/mesheditor/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/peer2p/mesheditor/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/peer2p/mesheditor/releases/tag/v1.8.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The source grant is Apache-2.0. An endpoint or diffusion model and generated textures have their own terms. Manual editing uses local compute. Model and image generation costs depend on the chosen local or hosted endpoint. [Source](https://github.com/peer2p/mesheditor/blob/main/README.md)

An edit being callable from a model does not establish mesh quality, printability or export fidelity. Inspect each generated edit and its file handoff. Source and documentation review.

### How it uses AI

An optional configured language or vision model invokes typed procedural tools for scene and mesh edits. A separate workflow can generate textures and apply them to the scene. [Source](https://github.com/peer2p/mesheditor/blob/main/README.md)

### Introduction

An optional configured language or vision model invokes typed procedural tools for scene and mesh edits. A separate workflow can generate textures and apply them to the scene. [Source 1](https://github.com/peer2p/mesheditor/blob/main/README.md)

### What it is good for

Prototype a terrain mesh with an assistant and refine the geometry and materials manually before export. [Source 1](https://github.com/peer2p/mesheditor/blob/main/README.md)

### Demo & examples

The README documents the modeling tool schemas, a terrain example and a multi-turn agent panel. It lists a browser component and desktop builds. [Source 1](https://github.com/peer2p/mesheditor/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/peer2p/mesheditor/blob/main/README.md)

1. Open the published browser route or use the documented desktop or source-build route.
2. Choose a supported model endpoint for the prompt-driven workflow and review what scene context it receives.
3. Start a new test scene containing a small heightfield or primitive.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/peer2p/mesheditor/blob/main/README.md)

1. Request a single terrain or material adjustment through the AI panel.
2. Inspect the applied procedure and compare its mesh against the previous scene. Refine geometry manually where needed.
3. Export a small supported model and check dimensions, materials and mesh topology in the consuming tool.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/peer2p/mesheditor/blob/main/README.md)

- **Hardware:** The browser graphics implementation and optional model inference have separate hardware demands. No general RAM or VRAM minimum was established.
- **Software:** Browser/WebGL and TypeScript project with the optional Electron builds and BYO model endpoint or local bridge described by the maintainer.
- **Platforms:** Browser and published desktop routes are documented for macOS, Windows and Linux. Touch controls are documented separately from desktop tooling.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/peer2p/mesheditor/blob/main/LICENSE) [Source 2](https://github.com/peer2p/mesheditor/blob/main/README.md)

- **Code:** Apache-2.0
- **Weights:** The source grant is Apache-2.0. An endpoint or diffusion model and generated textures have their own terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Manual editing uses local compute. Model and image generation costs depend on the chosen local or hosted endpoint.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/peer2p/mesheditor/blob/main/README.md)

### Limitations

An edit being callable from a model does not establish mesh quality, printability or export fidelity. Inspect each generated edit and its file handoff. [Source 1](https://github.com/peer2p/mesheditor/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/peer2p/mesheditor)
- [Documentation](https://github.com/peer2p/mesheditor/blob/main/README.md)

## Quest 3 AR and Web Vision

WebXR, VR & AR · Creative learning & authoring · Interactive, immersive & live media

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Create a small spatial-media teaching demo that labels visible objects through a camera or Quest 3.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read the complete GNU GPL version 3 conditions and application instructions. Compared all operative conditions against the publisher text. The appendix uses the FSF license link. The README declares GPLv3 for the app. [Source](https://github.com/AIForVet/vr-aiforvet/blob/main/LICENSE)
- **Creative results · documented:** The authors describe a passthrough mode on Meta Quest 3 and a two-dimensional camera mode for desktop and mobile. The class vocabulary is the published detector's, with different spatial behavior by mode. [Source](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The application uses GPLv3. The detector, browser graphics libraries and third-party assets retain their own terms. Browser inference uses the device, plus model loading and possible static hosting costs. No mandatory paid inference API is documented for this route. [Source](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)

Only the model's supported classes can be labeled. Camera angle, lighting and device permissions affect stability, and a camera overlay does not establish accessibility outcomes. Source and documentation review.

### How it uses AI

The project's COCO-SSD model detects set object classes via TensorFlow.js. The app maps detections to spatial labels in WebXR and provides a camera simulation mode. [Source](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)

### Introduction

The project's COCO-SSD model detects set object classes via TensorFlow.js. The app maps detections to spatial labels in WebXR and provides a camera simulation mode. [Source 1](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)

### What it is good for

Create a small spatial-media teaching demo that labels visible objects through a camera or Quest 3. [Source 1](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)

### Demo & examples

The authors describe a passthrough mode on Meta Quest 3 and a two-dimensional camera mode for desktop and mobile. The class vocabulary is the published detector's, with different spatial behavior by mode. [Source 1](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)

1. Serve the source's static app through an HTTPS origin supporting camera access.
2. Pick the documented Quest 3 session or a supported camera browser for the flat preview.
3. Use the dependency versions and model distribution referenced by the project.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)

1. Point the camera at a small collection of ordinary objects with known detector classes.
2. Compare the event stream of labels with the physical scene, then move one object to observe a change in the overlay.
3. Test projected or screen-captured teaching output before presenting it.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)

- **Hardware:** A camera-enabled device is required. The documented immersive path targets Meta Quest 3. No general memory minimum or inference benchmark was found.
- **Software:** The project lists TensorFlow.js COCO-SSD, Three.js and an HTTPS origin with camera and WebXR permission.
- **Platforms:** Quest 3 for the documented immersive path, with desktop and mobile webcam routes. Other headsets need their own compatibility evidence.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/AIForVet/vr-aiforvet/blob/main/LICENSE) [Source 2](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)

- **Code:** GPL-3.0
- **Weights:** The application uses GPLv3. The detector, browser graphics libraries and third-party assets retain their own terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Browser inference uses the device, plus model loading and possible static hosting costs. No mandatory paid inference API is documented for this route.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)

### Limitations

Only the model's supported classes can be labeled. Camera angle, lighting and device permissions affect stability, and a camera overlay does not establish accessibility outcomes. [Source 1](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/AIForVet/vr-aiforvet)
- [Documentation](https://github.com/AIForVet/vr-aiforvet/blob/main/README.md)

## AI Video Editor

Editing, captions & post-production · Video, animation & film · Audio, music & voice

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Index event footage, map edits to a music track and review a small cut before rendering the final deliverable.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/freeknet/aivideoeditor/blob/main/LICENSE)
- **Creative results · documented:** The source publishes example edit panels, a guide through the assembly stages and explicit checks for crop, repeats and pace. [Source](https://github.com/freeknet/aivideoeditor/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/freeknet/aivideoeditor/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/freeknet/aivideoeditor/releases/tag/v0.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The editor is MIT. Model checkpoints, provider services, FFmpeg builds and music have independent terms. Local search and render use disk and compute. Provider-backed model editing may use a paid account. [Source](https://github.com/freeknet/aivideoeditor/blob/main/README.md)

Inspect automatic shot descriptions and suggested crop or pacing changes before approval. The author examples concern producing editorial footage from known sources. Source and documentation review.

### How it uses AI

A local vision model can describe shots for search and selection. The optional model-backed chat proposes edit changes and presents them as diffs for review. [Source](https://github.com/freeknet/aivideoeditor/blob/main/README.md)

### Introduction

A local vision model can describe shots for search and selection. The optional model-backed chat proposes edit changes and presents them as diffs for review. [Source 1](https://github.com/freeknet/aivideoeditor/blob/main/README.md)

### What it is good for

Index event footage, map edits to a music track and review a small cut before rendering the final deliverable. [Source 1](https://github.com/freeknet/aivideoeditor/blob/main/README.md)

### Demo & examples

The source publishes example edit panels, a guide through the assembly stages and explicit checks for crop, repeats and pace. [Source 1](https://github.com/freeknet/aivideoeditor/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/freeknet/aivideoeditor/blob/main/README.md)

1. Use the maintained Windows release or follow its documented Rust build steps.
2. Make FFmpeg available and run the editor's tool discovery.
3. Choose a compatible model or signed-in agent only for the assistance features you plan to use.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/freeknet/aivideoeditor/blob/main/README.md)

1. Create a project from short event footage and a rights-cleared music track.
2. Build a first cut and review the suggested differences from the index or chat.
3. Export a test version and compare captions, clip timing and crop against the plan.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/freeknet/aivideoeditor/blob/main/README.md)

- **Hardware:** The source documents local GPU captioning and an optional local chat model. Requirements vary by model and no universal minimum was established.
- **Software:** Windows 10 or 11 is the documented setup. FFmpeg is required. The source build adds Rust and the Windows build tools. Chat can use Claude Code, its API or a local llama.cpp server.
- **Platforms:** The reviewed workflow is documented for Windows. Support of other desktop OS versions remains unverified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/freeknet/aivideoeditor/blob/main/LICENSE) [Source 2](https://github.com/freeknet/aivideoeditor/blob/main/README.md)

- **Code:** MIT
- **Weights:** The editor is MIT. Model checkpoints, provider services, FFmpeg builds and music have independent terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local search and render use disk and compute. Provider-backed model editing may use a paid account.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/freeknet/aivideoeditor/blob/main/README.md)

### Limitations

Inspect automatic shot descriptions and suggested crop or pacing changes before approval. The author examples concern producing editorial footage from known sources. [Source 1](https://github.com/freeknet/aivideoeditor/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/freeknet/aivideoeditor)
- [Documentation](https://github.com/freeknet/aivideoeditor/blob/main/README.md)

## Zumen Editor Web

3D printing & generative CAD · Browser tools & web media · 3D, reconstruction & assets

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Inspect a technical drawing in a browser and ask the optional model assistant to help check or revise a scoped drafting detail.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/zumen-jp/zumen-editor-web/blob/main/LICENSE-APACHE)
- **Creative results · documented:** The Japanese README documents in-browser editing, standards checks and local file saving. The hosted editor corroborates the interface. AI access is a separate sign-in path. [Source](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source](https://editor.zumen.dev/) [Source](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source](https://editor.zumen.dev/) [Source](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** Code is offered under MIT or Apache-2.0. The bundled checking profiles have a CC BY 4.0 notice. The model and account are governed separately. Local drawing functions are documented without sign-in. AI usage follows plan allowances and the chosen host configuration. [Source](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source](https://editor.zumen.dev/) [Source](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)

A generated edit or profile check does not certify a technical drawing. Verify units, geometry and the selected profile before downstream use. Source and documentation review.

### How it uses AI

The app runs core file and geometry processing in a dedicated WebAssembly worker. Its OpenAI Agents SDK route can request drawing work through the tools exposed by the editor. [Source](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source](https://editor.zumen.dev/) [Source](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)

### Introduction

The app runs core file and geometry processing in a dedicated WebAssembly worker. Its OpenAI Agents SDK route can request drawing work through the tools exposed by the editor. [Source 1](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source 2](https://editor.zumen.dev/) [Source 3](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source 4](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)

### What it is good for

Inspect a technical drawing in a browser and ask the optional model assistant to help check or revise a scoped drafting detail. [Source 1](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source 2](https://editor.zumen.dev/) [Source 3](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source 4](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)

### Demo & examples

The Japanese README documents in-browser editing, standards checks and local file saving. The hosted editor corroborates the interface. AI access is a separate sign-in path. [Source 1](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source 2](https://editor.zumen.dev/) [Source 3](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source 4](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source 2](https://editor.zumen.dev/) [Source 3](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source 4](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)

1. Use a current Chrome build with the required browser file handling and graphics features.
2. For a local project, use the documented Node 24 setup and install dependencies.
3. Set up the documented account or client route if you need the AI tools.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source 2](https://editor.zumen.dev/) [Source 3](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source 4](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)

1. Open a copy of a supported test drawing and inspect one easy-to-measure feature.
2. Run a scoped drawing check or prompt-based edit and compare it with the original file.
3. Save locally and verify dimensions and drawing criteria in the receiving application.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source 2](https://editor.zumen.dev/) [Source 3](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source 4](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)

- **Hardware:** The docs cite WebGPU and WebAssembly SIMD browser capabilities. They give no general RAM or VRAM minimum.
- **Software:** Recent Google Chrome with WebGPU, OPFS and File System Access, plus Node.js 24+ for local development. Model assistance uses Sign in with ChatGPT and a supported account.
- **Platforms:** Browser-based. The required file and graphics capabilities need confirmation on the actual OS and browser.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/zumen-jp/zumen-editor-web/blob/main/LICENSE-APACHE) [Source 2](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source 3](https://editor.zumen.dev/) [Source 4](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source 5](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)

- **Code:** Apache-2.0
- **Weights:** Code is offered under MIT or Apache-2.0. The bundled checking profiles have a CC BY 4.0 notice. The model and account are governed separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local drawing functions are documented without sign-in. AI usage follows plan allowances and the chosen host configuration.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source 2](https://editor.zumen.dev/) [Source 3](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source 4](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)

### Limitations

A generated edit or profile check does not certify a technical drawing. Verify units, geometry and the selected profile before downstream use. [Source 1](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md) [Source 2](https://editor.zumen.dev/) [Source 3](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/LICENSE-MIT) [Source 4](https://raw.githubusercontent.com/zumen-jp/zumen-editor-web/refs/heads/main/public/assets/zumen/profiles-LICENSE.md)

### Get the tool

- [Repository](https://github.com/zumen-jp/zumen-editor-web)
- [Documentation](https://github.com/zumen-jp/zumen-editor-web/blob/main/README.md)

## S17 Motion Art

Motion capture & character animation · Video, animation & film · Typography, fonts & layout · Computational art & creative coding

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Build a short, beat-synced title sequence from editable Remotion scenes and rights-cleared source assets.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/LICENSE)
- **Creative results · documented:** The author documents a production case with frame-accurate sections, reusable effects and an author-reported cost breakdown. The example is specific to those assets and the selected service. [Source](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/saikizhou-cyber/s17-motion-art/releases/tag/v1.0.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The repository's own code is MIT. The third-party notices cover components ported from permissively licensed projects. Image generation, music and fonts have separate terms. Local render time and disk usage vary. Agent usage and optional generated material depend on the configured services. [Source](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)

The case study measures one author's workflow. Inspect frame timing, render compatibility and rights before delivery. Source and documentation review.

### How it uses AI

The publishing workflow uses a coding agent to plan beat-aligned cuts and produce editable composition code. An optional image generator can supply new static assets. [Source](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)

### Introduction

The publishing workflow uses a coding agent to plan beat-aligned cuts and produce editable composition code. An optional image generator can supply new static assets. [Source 1](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source 3](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)

### What it is good for

Build a short, beat-synced title sequence from editable Remotion scenes and rights-cleared source assets. [Source 1](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source 3](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)

### Demo & examples

The author documents a production case with frame-accurate sections, reusable effects and an author-reported cost breakdown. The example is specific to those assets and the selected service. [Source 1](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source 3](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source 3](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)

1. Set up the documented Remotion route with the required Node, Python and FFmpeg tools.
2. For agent-assisted planning, configure a compatible agent and review the selected workflow files before use.
3. Begin with an original title and a small set of approved assets.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source 3](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)

1. Map a short segment of the track to beats and assign a title entrance and exit.
2. Render a brief draft, inspect typography and adjust the edit in the timeline code.
3. Check the final render at the intended pixel size before adding more effects.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source 3](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)

- **Hardware:** The source documents a Chrome requirement for some shader effects. A general CPU, memory or GPU minimum for every effect was not established.
- **Software:** The maintained workflow specifies Node.js 18+, Python 3.10+, FFmpeg and Remotion 4, with a supported agent for AI planning.
- **Platforms:** The author provides shell and PowerShell paths, and documents a Git Bash route for the standalone effect library. Device/browser support depends on the selected effect.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/LICENSE) [Source 2](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source 3](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source 4](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)

- **Code:** MIT
- **Weights:** The repository's own code is MIT. The third-party notices cover components ported from permissively licensed projects. Image generation, music and fonts have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local render time and disk usage vary. Agent usage and optional generated material depend on the configured services.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source 3](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)

### Limitations

The case study measures one author's workflow. Inspect frame timing, render compatibility and rights before delivery. [Source 1](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/THIRD_PARTY_NOTICES.md) [Source 3](https://raw.githubusercontent.com/saikizhou-cyber/s17-motion-art/refs/heads/main/LICENSES/Apache-2.0.txt)

### Get the tool

- [Repository](https://github.com/saikizhou-cyber/s17-motion-art)
- [Documentation](https://github.com/saikizhou-cyber/s17-motion-art/blob/main/README.md)

## Motion Agent Toolkit

Video, animation & film · Typography, fonts & layout · Motion capture & character animation · Audio, music & voice

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Make a short narrated motion-graphics scene from editable compositions and locally synthesized speech.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Pulli69/motion-agent-toolkit/blob/main/LICENSE)
- **Creative results · documented:** The project documents separate scene WAVs, frame-count calculation and compositing examples. The maintainer describes timing padding for narration and transitions. [Source](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The code is MIT. Model checkpoints, voice files, sample designs and input sound effects retain separate terms. The documented Kokoro route runs locally. External agent plans and optional services have their own cost. [Source](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)

Check model voice fit, pronunciation and timing before publishing. The companion docs cover the local narration workflow, with no independent output comparison. Source and documentation review.

### How it uses AI

The toolkit includes a Kokoro ONNX narration path and Whisper alignment. Its agent skills help create motion scenes, then use the audio and word timings to place visual events. [Source](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)

### Introduction

The toolkit includes a Kokoro ONNX narration path and Whisper alignment. Its agent skills help create motion scenes, then use the audio and word timings to place visual events. [Source 1](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)

### What it is good for

Make a short narrated motion-graphics scene from editable compositions and locally synthesized speech. [Source 1](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)

### Demo & examples

The project documents separate scene WAVs, frame-count calculation and compositing examples. The maintainer describes timing padding for narration and transitions. [Source 1](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)

1. Select the documented workflow files for the chosen coding agent and platform.
2. Prepare the local FFmpeg and voice/alignment dependencies plus the cited model files.
3. Start a small Remotion example with one scene and a short original line of narration.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)

1. Generate one local narration clip and inspect its length and alignment.
2. Define an animated caption or title change using the scene timecodes.
3. Render a brief result and listen for clipped words, late graphics and timing drift.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)

- **Hardware:** Local voice and alignment performance depends on the selected device and model. No universal memory minimum is stated.
- **Software:** The source describes agent-specific setup plus Python packages and Kokoro voice files for the scoped audio path. FFmpeg and the scene renderer have separate requirements.
- **Platforms:** The maintainer documents PowerShell on Windows and shell instructions for macOS and Linux. Different render features may have additional dependencies.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Pulli69/motion-agent-toolkit/blob/main/LICENSE) [Source 2](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source 3](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)

- **Code:** MIT
- **Weights:** The code is MIT. Model checkpoints, voice files, sample designs and input sound effects retain separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The documented Kokoro route runs locally. External agent plans and optional services have their own cost.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)

### Limitations

Check model voice fit, pronunciation and timing before publishing. The companion docs cover the local narration workflow, with no independent output comparison. [Source 1](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Pulli69/motion-agent-toolkit/refs/heads/main/integrations/kokoro-tts.md)

### Get the tool

- [Repository](https://github.com/Pulli69/motion-agent-toolkit)
- [Documentation](https://github.com/Pulli69/motion-agent-toolkit/blob/main/README.md)

## Video Studio for Claude Code

Video, animation & film · Accessible live captions and signed media · Editing, captions & post-production

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Create an editable first cut with a local transcript and review caption reading speed.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/LICENSE)
- **Creative results · documented:** The repository documents an edit pipeline with captions, person masks and a safe-zone and caption-rate check. The examples describe specific assets and preset paths. [Source](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Viprasol-Tech/claude-video-editing-skills/releases/tag/v2.2.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The project software is MIT. Speech, masking and optional voice or separation models have their own terms and notices. Transcription and many renders use local compute. The host can use a signed-in plan or paid API access. [Source](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)

Model transcripts and masks require human review. Caption-fit rules and preset outputs can vary with language and footage. Source and documentation review.

### How it uses AI

The skills wrap FFmpeg edit automation with faster-whisper transcription and optional MediaPipe person masks. A Claude Code session coordinates the documented workflow. [Source](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)

### Introduction

The skills wrap FFmpeg edit automation with faster-whisper transcription and optional MediaPipe person masks. A Claude Code session coordinates the documented workflow. [Source 1](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)

### What it is good for

Create an editable first cut with a local transcript and review caption reading speed. [Source 1](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)

### Demo & examples

The repository documents an edit pipeline with captions, person masks and a safe-zone and caption-rate check. The examples describe specific assets and preset paths. [Source 1](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)

1. Review the project's documented plugin or local workflow files.
2. Prepare FFmpeg, documented Python packages and renderer dependencies required by the selected output path.
3. Configure the supported host and choose a short rights-cleared recording to inspect.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)

1. Transcribe an interview excerpt and review the actual words and line breaks.
2. Choose a rough cut and inspect caption placement and type readability.
3. Export a small example and compare A/V alignment and caption edits with the original.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)

- **Hardware:** The authors give approximate model-download sizes for transcription and person masking. Device and memory requirements depend on the selected processing path.
- **Software:** Claude Code with skills, FFmpeg and the Python dependencies listed by the maintainers. Some render paths require Playwright Chromium.
- **Platforms:** The source documents a local workflow with several OS-specific dependency routes. Test the selected local renderer and formal platform requirements before production.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/LICENSE) [Source 2](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)

- **Code:** MIT
- **Weights:** The project software is MIT. Speech, masking and optional voice or separation models have their own terms and notices.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Transcription and many renders use local compute. The host can use a signed-in plan or paid API access.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)

### Limitations

Model transcripts and masks require human review. Caption-fit rules and preset outputs can vary with language and footage. [Source 1](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Viprasol-Tech/claude-video-editing-skills)
- [Documentation](https://github.com/Viprasol-Tech/claude-video-editing-skills/blob/main/README.md)

## VideoBooth

Performance, projection & stage media · Physical, robotic & kinetic installations · Interactive, immersive & live media · Model-assisted rotoscoping and character animation

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a live portrait installation that responds to a participant's pose, then measure timing on the venue display.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete GPLv3 terms and application instructions. The project declares GPLv3 for booth code. Its selectable engines, checkpoints and presets have separately scoped terms. [Source](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/LICENSE)
- **Creative results · documented:** Maintainers publish a dated system audit and frame-timing benchmarks for two engines on an Ubuntu RTX 4090 machine. The samples describe particular synthetic-input tests and the live-camera rehearsal requirements. [Source](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The integration is GPLv3. Scope is separately marked CC BY-NC-SA 4.0 by the author, while the StreamDiffusion source has Apache-2.0 terms. Check the actual model weights for the chosen setup. Local rendering costs GPU time and storage. Scope and model terms may constrain a particular deployment even when the booth's own code is open source. [Source](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)

Engine changes and frame delivery can pause the screen. The reported timings apply to one test system and do not establish the experience with live visitors at another venue. Source and documentation review.

### How it uses AI

The booth sends camera frames through a depth-conditioned diffusion engine and displays synthesized moving portraits in a browser kiosk. The operator can adjust presets and choose the engine. [Source](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)

### Introduction

The booth sends camera frames through a depth-conditioned diffusion engine and displays synthesized moving portraits in a browser kiosk. The operator can adjust presets and choose the engine. [Source 1](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source 3](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source 4](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)

### What it is good for

Prototype a live portrait installation that responds to a participant's pose, then measure timing on the venue display. [Source 1](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source 3](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source 4](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)

### Demo & examples

Maintainers publish a dated system audit and frame-timing benchmarks for two engines on an Ubuntu RTX 4090 machine. The samples describe particular synthetic-input tests and the live-camera rehearsal requirements. [Source 1](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source 3](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source 4](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source 3](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source 4](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)

1. Use the documented Ubuntu 24.04 kiosk, supported camera and portrait display route.
2. Review the engine setup and select one locally licensed model path before preparing the booth.
3. Check device permissions, the kiosk connection and the technician preview during a rehearsal.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source 3](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source 4](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)

1. Start with an original visual preset and an authorized participant or test camera source.
2. Compare overlay timing, jitter and motion response across a short rehearsal.
3. Run the published timing measurement on the performance hardware and confirm that a reset starts a clean visitor session.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source 3](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source 4](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)

- **Hardware:** The documented build used an RTX 4090, Logitech Brio 4K camera and portrait display. These are the measured machine specifications.
- **Software:** Ubuntu 24.04, Chromium and the selected engine's GPU stack. The runbook describes mutually exclusive Scope and StreamDiffusion setups.
- **Platforms:** Ubuntu is the documented and tested production path. The publisher documents a separate unmaintained Windows contingency.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/LICENSE) [Source 2](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source 3](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source 4](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source 5](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)

- **Code:** GPL-3.0
- **Weights:** The integration is GPLv3. Scope is separately marked CC BY-NC-SA 4.0 by the author, while the StreamDiffusion source has Apache-2.0 terms. Check the actual model weights for the chosen setup.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local rendering costs GPU time and storage. Scope and model terms may constrain a particular deployment even when the booth's own code is open source.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source 3](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source 4](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)

### Limitations

Engine changes and frame delivery can pause the screen. The reported timings apply to one test system and do not establish the experience with live visitors at another venue. [Source 1](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/BENCHMARKS.md) [Source 3](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/docs/OPERATIONS.md) [Source 4](https://raw.githubusercontent.com/KomplexKapharnaum/VideoBooth/refs/heads/main/WINDOWS.md)

### Get the tool

- [Repository](https://github.com/KomplexKapharnaum/VideoBooth)
- [Documentation](https://github.com/KomplexKapharnaum/VideoBooth/blob/main/README.md)

## YuE2 MLX Swift

Mobile, edge & on-device creation · Audio, music & voice · Performance, projection & stage media

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Generate a short song study from original lyrics and an editable score on an Apple Silicon device.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/LICENSE)
- **Creative results · documented:** The maintainer supplies audio examples, numerical parity fixtures and release measurements. One iPhone 15 Pro Max test records stage timings and memory for draft and full generation. [Source](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source](https://vinceforge.com/en/pocketanthem/)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source](https://vinceforge.com/en/pocketanthem/)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/VincentGourbin/yue2-mlx-swift/releases/tag/v1.14.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The Swift project is MIT. The upstream YuE2 LM and VAE weights are CC BY-NC 4.0, with separately scoped tokenizer and bundled components. Inference can run on-device after downloading the models. Longer or full-quality songs take additional processing time and space. [Source](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source](https://vinceforge.com/en/pocketanthem/)

A benchmark and example audio describe specific profiles. Check lyric timing, language and unwanted variation on the intended source material. Source and documentation review.

### How it uses AI

The port uses YuE2 to plan an ABC score, generate semantic music tokens and render audio through an acoustic and waveform model. It exposes draft quality, stage checkpointing and a Swift integration. [Source](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source](https://vinceforge.com/en/pocketanthem/)

### Introduction

The port uses YuE2 to plan an ABC score, generate semantic music tokens and render audio through an acoustic and waveform model. It exposes draft quality, stage checkpointing and a Swift integration. [Source 1](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source 4](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source 5](https://vinceforge.com/en/pocketanthem/)

### What it is good for

Generate a short song study from original lyrics and an editable score on an Apple Silicon device. [Source 1](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source 4](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source 5](https://vinceforge.com/en/pocketanthem/)

### Demo & examples

The maintainer supplies audio examples, numerical parity fixtures and release measurements. One iPhone 15 Pro Max test records stage timings and memory for draft and full generation. [Source 1](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source 4](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source 5](https://vinceforge.com/en/pocketanthem/)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source 4](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source 5](https://vinceforge.com/en/pocketanthem/)

1. Choose the published CLI or the documented Swift package route on an Apple Silicon Mac.
2. Review YuE2 model terms and plan space for the selected packages before obtaining them.
3. Use the documented physical-device integration for a phone build, including its memory capability and model profile.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source 4](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source 5](https://vinceforge.com/en/pocketanthem/)

1. Supply original lyrics and a short duration for a single study.
2. Inspect the generated ABC plan and listen to a draft before asking the full decoder to render.
3. Compare timing and vocal intelligibility across the two versions and archive the score with the chosen audio.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source 4](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source 5](https://vinceforge.com/en/pocketanthem/)

- **Hardware:** The desktop guide lists Apple Silicon and about 8 GB of weight storage before additional packs. A measured iPhone 15 Pro Max configuration used around 3.4 GB peak. The phone figure applies to that model profile and test.
- **Software:** macOS 15 or later and Xcode 26+ are documented for the core build. Core AI needs the newer macOS path documented by the maintainer. The sample Swift phone integration uses iOS 27 and a physical device.
- **Platforms:** Apple Silicon macOS and the documented iPhone integration. The developer distributes a separate PocketAnthem app with platform-specific requirements.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/LICENSE) [Source 2](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source 3](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source 4](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source 5](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source 6](https://vinceforge.com/en/pocketanthem/)

- **Code:** MIT
- **Weights:** The Swift project is MIT. The upstream YuE2 LM and VAE weights are CC BY-NC 4.0, with separately scoped tokenizer and bundled components.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Inference can run on-device after downloading the models. Longer or full-quality songs take additional processing time and space.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source 4](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source 5](https://vinceforge.com/en/pocketanthem/)

### Limitations

A benchmark and example audio describe specific profiles. Check lyric timing, language and unwanted variation on the intended source material. [Source 1](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/VincentGourbin/yue2-mlx-swift/refs/heads/main/docs/iOS.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE) [Source 4](https://huggingface.co/m-a-p/YuE2-Vae/raw/main/LICENSE) [Source 5](https://vinceforge.com/en/pocketanthem/)

### Get the tool

- [Repository](https://github.com/VincentGourbin/yue2-mlx-swift)
- [Documentation](https://github.com/VincentGourbin/yue2-mlx-swift/blob/main/README.md)

## infetit radio

Mobile, edge & on-device creation · Audio, music & voice · Performance, projection & stage media

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Make an original short song sketch or prototype a local generative listening station across Apple devices.

Evidence checked: 2026-11-29. No local execution implied.

Why Experimental: The maintainer explicitly calls the current release an early prototype. Local generation needs a complete experimental model bundle and the published preview screenshots use sample audio. https://github.com/ferdinandl007/infetit-radio/blob/main/README.md

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ferdinandl007/infetit-radio/blob/main/LICENSE)
- **Creative results · documented:** The publisher documents a sample-audio interface, pinned model bundles and different mobile and Mac prompt limits. The screenshots come from an earlier build, and current model generation remains at prototype depth. [Source](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The software is MIT. The published YuE2 Core ML model bundles are CC BY-NC 4.0, with separate inputs, checkpoints and songwriting model terms. The documented route uses local device compute and downloads. The source does not establish a single storage or runtime cost across every device. [Source](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)

The maintainer identifies this as an early prototype and documents shorter prompt limits for mobile. Check the selected device and asset version before preparing a set. Source and documentation review.

### How it uses AI

The app prepares and renders YuE2 songs through local Metal and Core ML stages. It can accept a description or lyrics and load a separate local songwriting model where configured. [Source](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)

### Introduction

The app prepares and renders YuE2 songs through local Metal and Core ML stages. It can accept a description or lyrics and load a separate local songwriting model where configured. [Source 1](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source 2](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)

### What it is good for

Make an original short song sketch or prototype a local generative listening station across Apple devices. [Source 1](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source 2](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)

### Demo & examples

The publisher documents a sample-audio interface, pinned model bundles and different mobile and Mac prompt limits. The screenshots come from an earlier build, and current model generation remains at prototype depth. [Source 1](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source 2](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source 2](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)

1. Use the documented Swift and Xcode setup for the foreground app.
2. Match the pinned Core ML asset package to the Mac or iOS/iPadOS deployment target.
3. Review model terms and checksum the asset package according to the publisher's instructions.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source 2](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)

1. Open a sample station or enter original lyrics for a small test song.
2. Choose a short generation matched to the device's token limit, then listen for continuity and lyric timing.
3. Keep the source lyrics and model settings with a successful draft.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source 2](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)

- **Hardware:** The models require compatible Apple hardware and space for a complete deployment-specific bundle. The documentation does not give a universal memory minimum.
- **Software:** Swift 6.2 or later as documented, plus current Xcode for the build. App targets are iOS/iPadOS 18 or macOS 15 and later.
- **Platforms:** Native Apple app with different Mac and mobile asset bundles. Exact generation performance depends on the target.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/ferdinandl007/infetit-radio/blob/main/LICENSE) [Source 2](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source 3](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source 4](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)

- **Code:** MIT
- **Weights:** The software is MIT. The published YuE2 Core ML model bundles are CC BY-NC 4.0, with separate inputs, checkpoints and songwriting model terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The documented route uses local device compute and downloads. The source does not establish a single storage or runtime cost across every device.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source 2](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)

### Limitations

The maintainer identifies this as an early prototype and documents shorter prompt limits for mobile. Check the selected device and asset version before preparing a set. [Source 1](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md) [Source 2](https://huggingface.co/ferdinandl007/vibeplayer-yue2-coreml/raw/main/README.md) [Source 3](https://huggingface.co/m-a-p/YuE2-3B/raw/main/LICENSE)

### Get the tool

- [Repository](https://github.com/ferdinandl007/infetit-radio)
- [Documentation](https://github.com/ferdinandl007/infetit-radio/blob/main/README.md)

## CompositionHelper

Mobile, edge & on-device creation · Photography, restoration & color · Images & design

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Practice framing a photograph with live subject hints and try a model-drafted color recipe on a copy.

Evidence checked: 2026-11-29. No local execution implied.

Why Experimental: The current platform guide says device acceptance and production signing are still in progress. The core workflow is offered through developer test builds. https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/MinJung-Go/CompositionHelper/blob/master/LICENSE)
- **Creative results · documented:** Both platform guides describe a composition exercise, saved copy workflow and sample photos. The maintainer's Color Studio screenshot is from the iOS simulator, and physical-device acceptance is tracked separately. [Source](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The source files are MIT. ML Kit and other platform SDKs, bundled sample photos, and the optional GLM and Gemini services are governed separately. Framing and local edits use device compute. An explicit AI request can send a resized photo and prompt to the selected provider and use its quota. [Source](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)

Composition hints are practice aids and do not measure artistic quality. The current project documents developer test builds and incomplete physical-device acceptance. Source and documentation review.

### How it uses AI

The camera apps use on-device subject detection to assist composition. A configured GLM or Gemini request can return a color recipe that the editor renders locally. [Source](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)

### Introduction

The camera apps use on-device subject detection to assist composition. A configured GLM or Gemini request can return a color recipe that the editor renders locally. [Source 1](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source 2](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source 3](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source 4](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)

### What it is good for

Practice framing a photograph with live subject hints and try a model-drafted color recipe on a copy. [Source 1](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source 2](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source 3](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source 4](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)

### Demo & examples

Both platform guides describe a composition exercise, saved copy workflow and sample photos. The maintainer's Color Studio screenshot is from the iOS simulator, and physical-device acceptance is tracked separately. [Source 1](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source 2](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source 3](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source 4](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source 2](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source 3](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source 4](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)

1. Choose the Android or iOS source branch and its developer installation guide.
2. Use the documented Android debug build or open the iOS project with compatible Xcode and device signing.
3. Confirm camera and library permissions. Configure a provider only if trying the optional color recipe.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source 2](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source 3](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source 4](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)

1. Choose one composition guide and frame a sample scene. Note which subject the app identified.
2. Open a copy of the photo and compare local adjustments with one prompted color recipe.
3. Save a separate export and check that the original and edit history are still available.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source 2](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source 3](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source 4](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)

- **Hardware:** Camera capture requires a physical device. The guides state OS and SDK requirements. A universal RAM or GPU minimum is undocumented.
- **Software:** Android 7 or later on the documented path, with JDK 17 and SDK 34 for development. The iOS guide lists iOS 16+, macOS and Xcode 15+.
- **Platforms:** Separate Android and iOS implementations with their own build steps. Both branches declare MIT code terms.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/MinJung-Go/CompositionHelper/blob/master/LICENSE) [Source 2](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source 3](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source 4](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source 5](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)

- **Code:** MIT
- **Weights:** The source files are MIT. ML Kit and other platform SDKs, bundled sample photos, and the optional GLM and Gemini services are governed separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Framing and local edits use device compute. An explicit AI request can send a resized photo and prompt to the selected provider and use its quota.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source 2](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source 3](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source 4](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)

### Limitations

Composition hints are practice aids and do not measure artistic quality. The current project documents developer test builds and incomplete physical-device acceptance. [Source 1](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md) [Source 2](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/master/docs/guides/ANDROID.md) [Source 3](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/README.md) [Source 4](https://raw.githubusercontent.com/MinJung-Go/CompositionHelper/refs/heads/ios/LICENSE)

### Get the tool

- [Repository](https://github.com/MinJung-Go/CompositionHelper)
- [Documentation](https://github.com/MinJung-Go/CompositionHelper/blob/master/README.md)

## AI Old Photo Restoration

Photography, restoration & color · Archives, media restoration & collections · Browser tools & web media · Neural film scan, color and reflection recovery

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Process a scanned photograph through an adjustable local restoration pipeline and compare each major pass.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/LICENSE)
- **Creative results · verified:** Inspected the publisher's staged comparison and crack-repair crop. This example confirms a colorized output and visible changes from the face pass. Horizontal cracks remain. Original color accuracy and general performance remain unverified. [Source](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md) [Source](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The orchestration code is MIT. DDColor, GFPGAN, Real-ESRGAN and their weights have separate terms and notices, with documented third-party exceptions in the face-restoration route. The reviewed local workflow uses compute and disk without a paid inference service. Initial model downloads are required. [Source](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md) [Source](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)

Face restoration can invent details. The author reports modest gains and stronger limits on heavily degraded photos. Check archival copies at each stage. Source and documentation review.

### How it uses AI

DDColor colorizes selected scans, Real-ESRGAN enlarges them and GFPGAN reconstructs facial features. The repair and finish stages also include classical image processing. [Source](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md) [Source](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)

### Introduction

DDColor colorizes selected scans, Real-ESRGAN enlarges them and GFPGAN reconstructs facial features. The repair and finish stages also include classical image processing. [Source 1](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source 3](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)

### What it is good for

Process a scanned photograph through an adjustable local restoration pipeline and compare each major pass. [Source 1](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source 3](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)

### Demo & examples

The published six-stage comparison shows a visibly colorized portrait and altered facial texture. Horizontal damage remains in the close-up. The author documents CPU processing and modest restoration results. [Source 1](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source 3](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source 3](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)

1. Use the documented Windows and Python 3.11 CPU setup for a first controlled example.
2. Review the pinned libraries and expected checksum information for the separate model downloads.
3. Start with the local web interface or the command-line pipeline and a copy of an original scan.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source 3](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)

1. Make a baseline pass with colorization or face restoration set conservatively.
2. Compare the retained intermediate stages with the original, especially fine lines and facial details.
3. Export a separate review copy. Keep the untouched scan and retain the processing settings.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source 3](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)

- **Hardware:** The source lists 8 GB RAM and 10 GB free disk as a minimum for its tested CPU route, with model downloads totaling about 1.7 GB.
- **Software:** Windows 10/11 and Python 3.11 with the pinned PyTorch and model dependencies. The author tested CPU. The optional CUDA route needs independent verification.
- **Platforms:** The author documents Windows testing. A browser interface is available from the local service.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/LICENSE) [Source 2](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md) [Source 3](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source 4](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)

- **Code:** MIT
- **Weights:** The orchestration code is MIT. DDColor, GFPGAN, Real-ESRGAN and their weights have separate terms and notices, with documented third-party exceptions in the face-restoration route.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The reviewed local workflow uses compute and disk without a paid inference service. Initial model downloads are required.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source 3](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)

### Limitations

Face restoration can invent details. The author reports modest gains and stronger limits on heavily degraded photos. Check archival copies at each stage. [Source 1](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/pipeline-steps.jpg) [Source 3](https://raw.githubusercontent.com/Hari-jith/AI-Photo-Restoration/refs/heads/main/docs/images/limitations-cracks.jpg)

### Get the tool

- [Repository](https://github.com/Hari-jith/AI-Photo-Restoration)
- [Documentation](https://github.com/Hari-jith/AI-Photo-Restoration/blob/main/README.md)

## Sperid Swift MLX

3D, reconstruction & assets · Photography, restoration & color · Semantic scene graphs and reusable 3D objects

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Turn a photo of an original object into a Gaussian splat for a scene preview and inspect it from several views.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/LICENSE)
- **Creative results · documented:** The maintainer publishes parity results against the Python implementation, release output formats and an M3 Max benchmark. The RealityKit view and output conversions are distinct parts of the pipeline. [Source](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source](https://huggingface.co/speridlabs/idol/raw/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source](https://huggingface.co/speridlabs/idol/raw/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/VincentGourbin/sperid-swift-mlx/releases/tag/v0.3.3)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The Swift port is MIT. Idol and the required feature encoders have separate weight terms and gates, including DINOv3 and FLUX.2-dev. After model access and downloads, local generation consumes device time, memory and disk. The tested turbo and full settings have different runtimes. [Source](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source](https://huggingface.co/speridlabs/idol/raw/main/README.md)

One view leaves occlusions and ambiguous geometry. Confirm scale, topology and materials for any export, especially if trying a mesh handoff. Source and documentation review.

### How it uses AI

The Swift implementation ports Speri Labs' Idol workflow through segmentation, feature encoders, flow-based denoising and Gaussian-splat decoding. [Source](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source](https://huggingface.co/speridlabs/idol/raw/main/README.md)

### Introduction

The Swift implementation ports Speri Labs' Idol workflow through segmentation, feature encoders, flow-based denoising and Gaussian-splat decoding. [Source 1](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/speridlabs/idol/raw/main/README.md)

### What it is good for

Turn a photo of an original object into a Gaussian splat for a scene preview and inspect it from several views. [Source 1](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/speridlabs/idol/raw/main/README.md)

### Demo & examples

The maintainer publishes parity results against the Python implementation, release output formats and an M3 Max benchmark. The RealityKit view and output conversions are distinct parts of the pipeline. [Source 1](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/speridlabs/idol/raw/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/speridlabs/idol/raw/main/README.md)

1. Choose the documented Swift package or CLI on an Apple Silicon Mac.
2. Review the required DINOv3, FLUX.2 and Idol weight access terms and disk requirement before acquiring the models.
3. Use the documented compatible OS and toolchain for the chosen CLI or RealityKit viewer.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/speridlabs/idol/raw/main/README.md)

1. Start with one clean photo of an original object and inspect the foreground isolation.
2. Generate the splat and rotate it, checking edges, missing geometry and how the unseen side was synthesized.
3. Export a test PLY or USDZ and reopen it in the actual destination before using it in a scene.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/speridlabs/idol/raw/main/README.md)

- **Hardware:** Apple Silicon. The author cites about 7.5 GB of weights and an approximately 11 GB process peak for one tested turbo setup on M3 Max.
- **Software:** macOS 15 or later for the CLI and core library. The sourced RealityKit viewer requires the documented version 27 stack. The project lists Xcode 27.
- **Platforms:** Apple Silicon Mac. The separate RealityKit view follows the platform-specific prerequisites in the source.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/LICENSE) [Source 2](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source 3](https://huggingface.co/speridlabs/idol/raw/main/README.md)

- **Code:** MIT
- **Weights:** The Swift port is MIT. Idol and the required feature encoders have separate weight terms and gates, including DINOv3 and FLUX.2-dev.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** After model access and downloads, local generation consumes device time, memory and disk. The tested turbo and full settings have different runtimes.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/speridlabs/idol/raw/main/README.md)

### Limitations

One view leaves occlusions and ambiguous geometry. Confirm scale, topology and materials for any export, especially if trying a mesh handoff. [Source 1](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/speridlabs/idol/raw/main/README.md)

### Get the tool

- [Repository](https://github.com/VincentGourbin/sperid-swift-mlx)
- [Documentation](https://github.com/VincentGourbin/sperid-swift-mlx/blob/main/README.md)

## Flux.2 Swift MLX

Images & design · Photography, restoration & color · VFX, compositing & relighting

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a small local image-generation or masked layout study from a model and inputs whose terms suit the project.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/LICENSE)
- **Creative results · documented:** The maintainer publishes command-line builds, a SwiftUI demo and model-specific examples. These demonstrate available interfaces, with checkpoint and device differences. [Source](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/VincentGourbin/flux-2-swift-mlx/releases/tag/v3.2.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The Swift source is MIT. FLUX.2 checkpoints have model-specific terms, and optional text, image or 3D components may add other agreements. Inference runs locally once the selected files are available. Large models, multiple checkpoints and optional add-ons have separate compute and storage demands. [Source](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)

Supported formats, masking behavior and memory depend on the chosen configuration. The documented optional 3D repair chain is separate from this image workflow. Source and documentation review.

### How it uses AI

The Swift implementation runs FLUX.2-family models on MLX and provides text-to-image and image-to-image routes. The source documents separate outpainting and optional enrichment components. [Source](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)

### Introduction

The Swift implementation runs FLUX.2-family models on MLX and provides text-to-image and image-to-image routes. The source documents separate outpainting and optional enrichment components. [Source 1](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)

### What it is good for

Prototype a small local image-generation or masked layout study from a model and inputs whose terms suit the project. [Source 1](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)

### Demo & examples

The maintainer publishes command-line builds, a SwiftUI demo and model-specific examples. These demonstrate available interfaces, with checkpoint and device differences. [Source 1](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)

1. Choose an official Apple Silicon release or follow the documented Swift build workflow.
2. Select one supported checkpoint and check its access, weight terms and memory requirements.
3. Open the documented CLI or SwiftUI sample with a modest local project.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)

1. Run one short prompt at a manageable size and inspect the generated image.
2. Try a masked edit or edge expansion only if the chosen model and app route support it.
3. Compare output boundaries and any altered regions before exporting the chosen study.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)

- **Hardware:** Apple Silicon is required by the documented MLX path. Check the selected checkpoint's memory and storage figures rather than using a single family-wide minimum.
- **Software:** The published desktop requirement is macOS 15 or later. Swift and MLX build prerequisites are versioned in the docs.
- **Platforms:** Apple Silicon macOS. The published Mac demo and optional Core ML integrations have separate dependencies.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/LICENSE) [Source 2](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source 3](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)

- **Code:** MIT
- **Weights:** The Swift source is MIT. FLUX.2 checkpoints have model-specific terms, and optional text, image or 3D components may add other agreements.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Inference runs locally once the selected files are available. Large models, multiple checkpoints and optional add-ons have separate compute and storage demands.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)

### Limitations

Supported formats, masking behavior and memory depend on the chosen configuration. The documented optional 3D repair chain is separate from this image workflow. [Source 1](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md) [Source 2](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/raw/main/README.md)

### Get the tool

- [Repository](https://github.com/VincentGourbin/flux-2-swift-mlx)
- [Documentation](https://github.com/VincentGourbin/flux-2-swift-mlx/blob/main/README.md)

## MLX Voxtral Swift

Audio, music & voice · Accessible media & assistive creation · Editing, captions & post-production

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Create a local text transcript from a short spoken recording and check it before editing captions.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/LICENSE)
- **Creative results · documented:** The repository documents a native Mac interface and exposes transcription examples, with separate speech-generation functionality and model setup. [Source](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/VincentGourbin/mlx-voxtral-swift/releases/tag/v2.2.2)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The Swift code is MIT. Voxtral recognition and synthesis model files and any included voices carry their own terms. Local inference needs model downloads and device compute. The scoped speech-recognition route does not require a hosted inference service. [Source](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)

The source does not establish accuracy for all accents, overlapping speakers, or timing exports. Check the text against the recording and use a separate timing workflow when needed. Source and documentation review.

### How it uses AI

The Swift port runs Voxtral speech recognition through MLX and exposes a CLI, a SwiftUI app and a reusable library. Select the speech-to-text workflow for transcription. [Source](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)

### Introduction

The Swift port runs Voxtral speech recognition through MLX and exposes a CLI, a SwiftUI app and a reusable library. Select the speech-to-text workflow for transcription. [Source 1](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source 2](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)

### What it is good for

Create a local text transcript from a short spoken recording and check it before editing captions. [Source 1](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source 2](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)

### Demo & examples

The repository documents a native Mac interface and exposes transcription examples, with separate speech-generation functionality and model setup. [Source 1](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source 2](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source 2](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)

1. Choose the published SwiftUI app, CLI or package workflow for a supported Apple Silicon Mac.
2. Acquire the documented transcription checkpoint and confirm its terms and format.
3. Open a short rights-cleared audio file through the transcription path.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source 2](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)

1. Run a baseline transcript with the source language selected as appropriate.
2. Listen against the transcript and correct words, proper names and line breaks.
3. Keep the corrected text next to the source recording for a later timed captioning pass.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source 2](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)

- **Hardware:** The documented backend requires Apple Silicon. Memory and storage for the specific quantized speech model are separate.
- **Software:** macOS 14 or later, Xcode 15 or later and Swift 6 according to the source build documentation. Runtime requirements depend on the selected app bundle.
- **Platforms:** The scope covered is its macOS transcription route. Additional voice features have separate model and platform considerations.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/LICENSE) [Source 2](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source 3](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)

- **Code:** MIT
- **Weights:** The Swift code is MIT. Voxtral recognition and synthesis model files and any included voices carry their own terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local inference needs model downloads and device compute. The scoped speech-recognition route does not require a hosted inference service.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source 2](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)

### Limitations

The source does not establish accuracy for all accents, overlapping speakers, or timing exports. Check the text against the recording and use a separate timing workflow when needed. [Source 1](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md) [Source 2](https://huggingface.co/mistralai/Voxtral-mini-3B-2507/raw/main/README.md)

### Get the tool

- [Repository](https://github.com/VincentGourbin/mlx-voxtral-swift)
- [Documentation](https://github.com/VincentGourbin/mlx-voxtral-swift/blob/main/README.md)

## TD Universal Toolkit

Physical, robotic & kinetic installations · Computational art & creative coding · Node-based motion graphics and procedural handoffs

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Create and inspect a small projected-visual network using model-assisted TouchDesigner edits and viewport feedback.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/kalektika/td-universal-toolkit/blob/master/LICENSE)
- **Creative results · documented:** The maintainer documents the preview feedback loop, a batch builder and testing against two named TouchDesigner versions. [Source](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The toolkit software is MIT. TouchDesigner and optional hosted language or vision models have their own terms. Host license and agent usage depend on the chosen deployment, model account and use. Local preview and rendering use host compute. [Source](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)

Operator support depends on the host version. Inspect proposed network edits and check actual output instead of relying on a successful tool reply. Source and documentation review.

### How it uses AI

The open bridge lets a connected model client create and modify native TouchDesigner operators, inspect errors and use a captured preview as evidence for its next edit. [Source](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)

### Introduction

The open bridge lets a connected model client create and modify native TouchDesigner operators, inspect errors and use a captured preview as evidence for its next edit. [Source 1](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### What it is good for

Create and inspect a small projected-visual network using model-assisted TouchDesigner edits and viewport feedback. [Source 1](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### Demo & examples

The maintainer documents the preview feedback loop, a batch builder and testing against two named TouchDesigner versions. [Source 1](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

1. Choose the documented Windows project bootstrap or manual installation route.
2. Load the provided bridge component into a fresh TouchDesigner project and connect the selected MCP-compatible AI client.
3. Confirm the bridge is reachable from the client and check one preview before allowing an edit.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

1. Describe a simple operator chain for an audio-reactive color or geometry change.
2. Inspect the created nodes, connections and live preview against the request.
3. Save a distinct project copy and compare consistent behavior with two input levels.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

- **Hardware:** The toolkit gives no standalone GPU or RAM minimum. The required TouchDesigner host has its own system requirements.
- **Software:** The maintainer lists Node.js 18 or later, the bridge component and an MCP client. TouchDesigner 2023.11340 and 2025.30000 are cited as tested versions.
- **Platforms:** The author documents a Windows bootstrap and manual MCP setup. The live bridge depends on the supported TouchDesigner host.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/kalektika/td-universal-toolkit/blob/master/LICENSE) [Source 2](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source 3](https://derivative.ca/UserGuide/Licensing) [Source 4](https://derivative.ca/download)

- **Code:** MIT
- **Weights:** The toolkit software is MIT. TouchDesigner and optional hosted language or vision models have their own terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Host license and agent usage depend on the chosen deployment, model account and use. Local preview and rendering use host compute.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### Limitations

Operator support depends on the host version. Inspect proposed network edits and check actual output instead of relying on a successful tool reply. [Source 1](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### Get the tool

- [Repository](https://github.com/kalektika/td-universal-toolkit)
- [Documentation](https://github.com/kalektika/td-universal-toolkit/blob/master/README.md)

## MindDesigner

Performance, projection & stage media · Physical, robotic & kinetic installations · Node-based motion graphics and procedural handoffs

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Build a simple audio-reactive texture or particle network in TouchDesigner from a model-assisted description.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Pantani/tdmcp/blob/main/LICENSE)
- **Creative results · documented:** The maintainer publishes a first-visual tutorial and recipes. The bridge can return project state and image previews so an operator can assess the result. [Source](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source](https://pantani.github.io/tdmcp/guide/first-visual) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source](https://pantani.github.io/tdmcp/guide/first-visual) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Pantani/tdmcp/releases/tag/v0.13.2)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** MindDesigner's bridge and MCP service are MIT. TouchDesigner and the chosen model client retain separate terms. Local rendering uses the workstation. The host's license differs between noncommercial and paid work, and the model client's account may bill usage. [Source](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source](https://pantani.github.io/tdmcp/guide/first-visual) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)

Model-assisted edits can select an operator or parameter that behaves differently in another host version. Confirm incoming media, graph errors and visual behavior together. Source and documentation review.

### How it uses AI

The MCP service provides a model with operator references and an in-app bridge for constructing and inspecting native TouchDesigner graphs. [Source](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source](https://pantani.github.io/tdmcp/guide/first-visual) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)

### Introduction

The MCP service provides a model with operator references and an in-app bridge for constructing and inspecting native TouchDesigner graphs. [Source 1](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source 2](https://pantani.github.io/tdmcp/guide/first-visual) [Source 3](https://derivative.ca/UserGuide/Licensing) [Source 4](https://derivative.ca/download)

### What it is good for

Build a simple audio-reactive texture or particle network in TouchDesigner from a model-assisted description. [Source 1](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source 2](https://pantani.github.io/tdmcp/guide/first-visual) [Source 3](https://derivative.ca/UserGuide/Licensing) [Source 4](https://derivative.ca/download)

### Demo & examples

The maintainer publishes a first-visual tutorial and recipes. The bridge can return project state and image previews so an operator can assess the result. [Source 1](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source 2](https://pantani.github.io/tdmcp/guide/first-visual) [Source 3](https://derivative.ca/UserGuide/Licensing) [Source 4](https://derivative.ca/download)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source 2](https://pantani.github.io/tdmcp/guide/first-visual) [Source 3](https://derivative.ca/UserGuide/Licensing) [Source 4](https://derivative.ca/download)

1. Use a supported TouchDesigner build and choose the documented packaged extension or source route.
2. Enable the project bridge and connect a compatible agent client.
3. Confirm the documented current status call before working on a small new project.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source 2](https://pantani.github.io/tdmcp/guide/first-visual) [Source 3](https://derivative.ca/UserGuide/Licensing) [Source 4](https://derivative.ca/download)

1. Choose the first-visual exercise and define a single input and output.
2. Ask for a simple graph, inspect its parameters and compare the preview with the intended effect.
3. Keep the manual graph editable and test the audio response on the machine used for the show.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source 2](https://pantani.github.io/tdmcp/guide/first-visual) [Source 3](https://derivative.ca/UserGuide/Licensing) [Source 4](https://derivative.ca/download)

- **Hardware:** Hardware follows the TouchDesigner host and the selected workload. A separate minimum for the bridge is undocumented.
- **Software:** The published source-build path calls for Node.js 22 or later. The packaged extension has its own install instructions. Both paths require TouchDesigner and an MCP-compatible client.
- **Platforms:** The native host is supported on the platforms listed by Derivative. The documented integration must be matched to the installed host and client.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Pantani/tdmcp/blob/main/LICENSE) [Source 2](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source 3](https://pantani.github.io/tdmcp/guide/first-visual) [Source 4](https://derivative.ca/UserGuide/Licensing) [Source 5](https://derivative.ca/download)

- **Code:** MIT
- **Weights:** MindDesigner's bridge and MCP service are MIT. TouchDesigner and the chosen model client retain separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local rendering uses the workstation. The host's license differs between noncommercial and paid work, and the model client's account may bill usage.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source 2](https://pantani.github.io/tdmcp/guide/first-visual) [Source 3](https://derivative.ca/UserGuide/Licensing) [Source 4](https://derivative.ca/download)

### Limitations

Model-assisted edits can select an operator or parameter that behaves differently in another host version. Confirm incoming media, graph errors and visual behavior together. [Source 1](https://github.com/Pantani/tdmcp/blob/main/README.md) [Source 2](https://pantani.github.io/tdmcp/guide/first-visual) [Source 3](https://derivative.ca/UserGuide/Licensing) [Source 4](https://derivative.ca/download)

### Get the tool

- [Repository](https://github.com/Pantani/tdmcp)
- [Documentation](https://github.com/Pantani/tdmcp/blob/main/README.md)

## TD Atlas

Physical, robotic & kinetic installations · Computational art & creative coding · Node-based motion graphics and procedural handoffs

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Inspect an existing TouchDesigner project and make one small model-assisted network change with a journaled undo step.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/grigabyte/td-atlas/blob/main/LICENSE)
- **Creative results · documented:** The source documents graph inspection, per-call journaling and batch undo, with an offline path for `.toe` inspection. It describes what the host probe can observe. [Source](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/grigabyte/td-atlas/releases/tag/v0.3.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** TD Atlas is MIT. The TouchDesigner host and model provider retain their own licenses and operating terms. Cost depends on TouchDesigner entitlement, the AI client's plan and local rendering. [Source](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)

A complete operator listing cannot reveal every object state or diagnose all rendering issues. Verify mutations and visible behavior in the live project. Source and documentation review.

### How it uses AI

An MCP client uses a probed operator index, a live local bridge and an offline project reader. The model can ground a patch in actual host parameter names and compare evidence after it. [Source](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)

### Introduction

An MCP client uses a probed operator index, a live local bridge and an offline project reader. The model can ground a patch in actual host parameter names and compare evidence after it. [Source 1](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### What it is good for

Inspect an existing TouchDesigner project and make one small model-assisted network change with a journaled undo step. [Source 1](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### Demo & examples

The source documents graph inspection, per-call journaling and batch undo, with an offline path for `.toe` inspection. It describes what the host probe can observe. [Source 1](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

1. Prepare the documented TouchDesigner and Python setup on the same Mac or Windows host.
2. Connect the MCP bridge and generate the local operator index for the installed build.
3. Open a copy of a small project and inspect its network before applying changes.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

1. Ask for a single editable graph adjustment and confirm which operator it touches.
2. Compare the preview and operator state before and after the patch.
3. Review the journal or use the batch undo while checking that the original graph is intact.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

- **Hardware:** The host's GPU and memory demands depend on the graph. The MCP bridge has no documented standalone hardware minimum.
- **Software:** Python 3.11 or newer, a current compatible TouchDesigner build and an MCP-enabled agent.
- **Platforms:** macOS and Windows setup is documented. The service's offline inspection and live bridge have different requirements.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/grigabyte/td-atlas/blob/main/LICENSE) [Source 2](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source 3](https://derivative.ca/UserGuide/Licensing) [Source 4](https://derivative.ca/download)

- **Code:** MIT
- **Weights:** TD Atlas is MIT. The TouchDesigner host and model provider retain their own licenses and operating terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Cost depends on TouchDesigner entitlement, the AI client's plan and local rendering.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### Limitations

A complete operator listing cannot reveal every object state or diagnose all rendering issues. Verify mutations and visible behavior in the live project. [Source 1](https://github.com/grigabyte/td-atlas/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### Get the tool

- [Repository](https://github.com/grigabyte/td-atlas)
- [Documentation](https://github.com/grigabyte/td-atlas/blob/main/README.md)

## TDPilot

Physical, robotic & kinetic installations · Interactive, immersive & live media · Node-based motion graphics and procedural handoffs

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Build a bounded TouchDesigner feedback or particle graph and verify its output and rollback in the current host.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/dreamrec/TDPilot/blob/main/LICENSE)
- **Creative results · documented:** The maintainer documents native transactions, separate Windows and macOS validation references and a moving feedback example. Verification of graph behavior still depends on the exact project. [Source](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/dreamrec/TDPilot/releases/tag/v2.6.2)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The software is MIT. TouchDesigner and chosen hosted model use have separate terms. Add-on knowledge packs can carry their own notices. Local graph IO and rendering use the workstation. The host and agent have plan-specific terms and resource costs. [Source](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)

Zero graph errors alone provides limited evidence of a correct performance cue. Inspect actual moving output, original media and device timing. Source and documentation review.

### How it uses AI

The MCP bridge provides typed live edits, a local operator atlas and readback of visual state. A model client plans edits and can invoke the package's transaction and validation routes. [Source](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source](https://derivative.ca/UserGuide/Licensing) [Source](https://derivative.ca/download)

### Introduction

The MCP bridge provides typed live edits, a local operator atlas and readback of visual state. A model client plans edits and can invoke the package's transaction and validation routes. [Source 1](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### What it is good for

Build a bounded TouchDesigner feedback or particle graph and verify its output and rollback in the current host. [Source 1](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### Demo & examples

The maintainer documents native transactions, separate Windows and macOS validation references and a moving feedback example. Verification of graph behavior still depends on the exact project. [Source 1](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

1. Choose the supported MCP client installation route and matching packaged bridge.
2. Load the current bridge component in a new TouchDesigner project and confirm its version pairing.
3. Run connection and platform inspection before requesting a scoped graph edit.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

1. Ask for one dynamic feedback visual with a specific target parameter and expected timing.
2. Inspect the resulting network and compare actual viewport movement across a short recording.
3. Try a reversible small patch, check its rollback and save a distinct project copy.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

- **Hardware:** The maintainer identifies a tested Windows RTX path. Required resources depend on the host project and its visual operators.
- **Software:** Python 3.11 or newer for the documented runtime, TouchDesigner and a compatible MCP client. The README names specific validated host builds.
- **Platforms:** Live host references cover Windows and macOS. Use the publisher’s exact bridge and runtime pairing on the chosen build.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/dreamrec/TDPilot/blob/main/LICENSE) [Source 2](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source 3](https://derivative.ca/UserGuide/Licensing) [Source 4](https://derivative.ca/download)

- **Code:** MIT
- **Weights:** The software is MIT. TouchDesigner and chosen hosted model use have separate terms. Add-on knowledge packs can carry their own notices.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local graph IO and rendering use the workstation. The host and agent have plan-specific terms and resource costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### Limitations

Zero graph errors alone provides limited evidence of a correct performance cue. Inspect actual moving output, original media and device timing. [Source 1](https://github.com/dreamrec/TDPilot/blob/main/README.md) [Source 2](https://derivative.ca/UserGuide/Licensing) [Source 3](https://derivative.ca/download)

### Get the tool

- [Repository](https://github.com/dreamrec/TDPilot)
- [Documentation](https://github.com/dreamrec/TDPilot/blob/main/README.md)

## Drifting Away

Physical, robotic & kinetic installations · Storyboarding, narrative & comics · Interactive, immersive & live media

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Run a two-station conversational artwork with participant-controlled speech and intentional model-generated reinterpretation.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read all 15 articles and the compatible-license appendix, compared with the full EUPL 1.2 text. Word spacing, quotation marks and line wrapping differ. The model and transcription runtimes have separate terms. [Source](https://github.com/matsurinoyama/driftingAway/blob/master/LICENSE.md)
- **Creative results · documented:** The documented installation includes multiple display surfaces, conversation phases and a bilingual experience flow. Model changes are part of the artwork's intended behavior. [Source](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** EUPL-1.2 covers software. MLX Whisper and the selected local or hosted language model carry independent terms. Local transcription uses device compute. Dialogue costs and data handling depend on the selected provider or local model. [Source](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)

Spoken results depend on microphone layout, language and provider response time. Rehearse the installation to check display timing and intentional misinterpretation. Source and documentation review.

### How it uses AI

The source uses local MLX Whisper transcription and a selected language model to rewrite each participant's dialogue before display. The installation gives each station its own view and keeps operator controls separate. [Source](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)

### Introduction

The source uses local MLX Whisper transcription and a selected language model to rewrite each participant's dialogue before display. The installation gives each station its own view and keeps operator controls separate. [Source 1](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source 2](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)

### What it is good for

Run a two-station conversational artwork with participant-controlled speech and intentional model-generated reinterpretation. [Source 1](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source 2](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)

### Demo & examples

The documented installation includes multiple display surfaces, conversation phases and a bilingual experience flow. Model changes are part of the artwork's intended behavior. [Source 1](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source 2](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source 2](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)

1. Use the documented Apple Silicon Mac and Python setup.
2. Choose the published transcription checkpoint and one compatible dialogue model backend.
3. Open the separate participant and control pages, then check language controls and microphones before a rehearsal.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source 2](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)

1. Rehearse with a brief original dialogue and explicit participant consent for the selected model route.
2. Compare source speech, visible reinterpretation and room-view timing across the two stations.
3. Reset the session and verify that the prior conversation is cleared according to the documented flow.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source 2](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)

- **Hardware:** The maintainer lists Apple Silicon and a set of display, keyboard and audio devices. A combined RAM minimum for alternative models is undocumented.
- **Software:** macOS on Apple Silicon, Python 3.11 or newer and a browser with WebSockets and Web Audio. The transcription and dialogue backends are configured separately.
- **Platforms:** The installation host uses macOS and Apple Silicon. Participant and operator views run in compatible browsers.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/matsurinoyama/driftingAway/blob/master/LICENSE.md) [Source 2](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source 3](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)

- **Code:** EUPL-1.2
- **Weights:** EUPL-1.2 covers software. MLX Whisper and the selected local or hosted language model carry independent terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local transcription uses device compute. Dialogue costs and data handling depend on the selected provider or local model.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source 2](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)

### Limitations

Spoken results depend on microphone layout, language and provider response time. Rehearse the installation to check display timing and intentional misinterpretation. [Source 1](https://github.com/matsurinoyama/driftingAway/blob/master/README.md) [Source 2](https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/eupl_v1.2_en.pdf)

### Get the tool

- [Repository](https://github.com/matsurinoyama/driftingAway)
- [Documentation](https://github.com/matsurinoyama/driftingAway/blob/master/README.md)

## Chrono-Tactile

WebXR, VR & AR · Games & production pipelines · Interactive, immersive & live media

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype an original browser-based spatial puzzle and compare a model-assisted change with a manual tabletop edit.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/LICENSE)
- **Creative results · documented:** The author supplies a competition walkthrough and screen examples for the puzzle editor and headset controls. These demonstrate the intended input and editor flow. [Source](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The app code is MIT. Model provider, speech service and included media have separate terms. The local puzzle rules use device compute. Configured cloud inference and speech use can incur charges. [Source](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)

Documented example model names can have different availability by provider and date. Validate connectivity and actual puzzle state before a demonstration. Source and documentation review.

### How it uses AI

The app uses a model-backed spatial assistant to propose structured puzzle changes and hints. It also documents a deterministic fallback if configured cloud tiers cannot respond. [Source](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)

### Introduction

The app uses a model-backed spatial assistant to propose structured puzzle changes and hints. It also documents a deterministic fallback if configured cloud tiers cannot respond. [Source 1](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)

### What it is good for

Prototype an original browser-based spatial puzzle and compare a model-assisted change with a manual tabletop edit. [Source 1](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)

### Demo & examples

The author supplies a competition walkthrough and screen examples for the puzzle editor and headset controls. These demonstrate the intended input and editor flow. [Source 1](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)

1. Prepare the published web app dependencies and select desktop or the documented WebXR route.
2. Choose a documented provider tier for model-assisted actions and confirm availability for your account.
3. Open an original test room and check baseline desktop or headset controls first.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)

1. Place one puzzle element and give the scene a simple goal.
2. Request one change from the assistant and inspect whether the change produces the intended puzzle behavior.
3. Compare model output with the manual and fallback routes across a small group of scenes.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)

- **Hardware:** The source documents a Quest-oriented route and browser test controls. A universal GPU or headset performance guarantee is undocumented.
- **Software:** The web app has a Node-based development path. The scoped model route requires a supported provider, while the rules fallback is local.
- **Platforms:** The author documents browser desktop simulation and a compatible Quest WebXR path. Support for other headset and browser combinations remains unverified.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/LICENSE) [Source 2](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)

- **Code:** MIT
- **Weights:** The app code is MIT. Model provider, speech service and included media have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The local puzzle rules use device compute. Configured cloud inference and speech use can incur charges.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)

### Limitations

Documented example model names can have different availability by provider and date. Validate connectivity and actual puzzle state before a demonstration. [Source 1](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/fokrulanthro16-eng/chrono-tactile)
- [Documentation](https://github.com/fokrulanthro16-eng/chrono-tactile/blob/main/README.md)

## Hermes Filmmaking Advisor

Video, animation & film · Creative learning & authoring · Photography, restoration & color

Completes an earlier screened record with a documented setup, first-use workflow and platform scope.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Plan and critique a small original film exercise with a cinematography rubric and an editable shot plan.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/LICENSE)
- **Creative results · documented:** The publisher includes scope and example exercises plus reusable reference files in Indonesian and English. These document a teaching workflow. [Source](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The project's workflow source files are MIT. AI services, book excerpts, reference footage and downstream production assets have their own terms. The model client may require a plan or charge for usage. Draft documents and guidance can be edited locally. [Source](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)

An advisory output needs a producer's review. The publisher's examples document teaching structure and do not establish production success. Source and documentation review.

### How it uses AI

The open prompt and workflow suite gives compatible model clients a staged filmmaking advisory workflow. Its creative guide covers composition, lens choices, coverage and evaluation. [Source](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)

### Introduction

The open prompt and workflow suite gives compatible model clients a staged filmmaking advisory workflow. Its creative guide covers composition, lens choices, coverage and evaluation. [Source 1](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)

### What it is good for

Plan and critique a small original film exercise with a cinematography rubric and an editable shot plan. [Source 1](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)

### Demo & examples

The publisher includes scope and example exercises plus reusable reference files in Indonesian and English. These document a teaching workflow. [Source 1](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)

1. Choose the dedicated filmmaking guide and a compatible model client from the publisher’s documentation.
2. Use the documented manual workspace setup for a small original project.
3. Check which source and project files the client will read before requesting a plan.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)

1. Describe an original scene, available locations, lighting and intended audience.
2. Ask for a short shot list and compare its framing and practical constraints against the teaching rubric.
3. Revise the editable plan and validate lenses, permissions and production details for the actual shoot.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)

- **Hardware:** The advisory workflow depends on the selected model client. No universal workstation hardware requirement is documented.
- **Software:** The suite supports several agent clients and optional automation helpers. The scoped manual route uses the published advisory materials inside a compatible agent.
- **Platforms:** The publisher documents platform-specific setup paths including Windows. The advisory output depends on the chosen client and content workflow.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/LICENSE) [Source 2](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source 3](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)

- **Code:** MIT
- **Weights:** The project's workflow source files are MIT. AI services, book excerpts, reference footage and downstream production assets have their own terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The model client may require a plan or charge for usage. Draft documents and guidance can be edited locally.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)

### Limitations

An advisory output needs a producer's review. The publisher's examples document teaching structure and do not establish production success. [Source 1](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/refs/heads/main/skills/filmmaking-videography-photography-s2/SKILL.md)

### Get the tool

- [Repository](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills)
- [Documentation](https://github.com/zidanaisar624/hermes-mfa-filmmaking-and-agent-skills/blob/main/README.md)

## Image Metadata for WordPress

Accessible media & assistive creation · Creative publishing & presentation · Images & design

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Draft alt text and captions for new assets in a small publishing library while preserving existing editor-authored text.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read the complete GPLv2 conditions. The archive uses the FSF web address and updated explanatory appendix wording. The extension explicitly declares the option to use version 2 or a later version. [Source](https://github.com/Poseidonas/image-metadata/blob/main/LICENSE)
- **Creative results · documented:** The README documents eligibility rules, per-field behavior and limits on a batch. Existing manually edited fields remain protected by its stated matching logic. [Source](https://github.com/Poseidonas/image-metadata/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/Poseidonas/image-metadata/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Poseidonas/image-metadata/releases/tag/v1.0.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The project declares GPL-2.0-or-later. Provider terms and input image rights are separate. Generation can use the selected provider's quota. WordPress hosting and optional batch work have their own resource costs. [Source](https://github.com/Poseidonas/image-metadata/blob/main/README.md)

Generic image description can miss the purpose of an image in context. Confirm each important alt text and check automated scope on a small library first. Source and documentation review.

### How it uses AI

The extension asks the configured WordPress AI provider to describe eligible media images and fills empty or generated-default fields. It supports per-item and controlled batch workflows. [Source](https://github.com/Poseidonas/image-metadata/blob/main/README.md)

### Introduction

The extension asks the configured WordPress AI provider to describe eligible media images and fills empty or generated-default fields. It supports per-item and controlled batch workflows. [Source 1](https://github.com/Poseidonas/image-metadata/blob/main/README.md)

### What it is good for

Draft alt text and captions for new assets in a small publishing library while preserving existing editor-authored text. [Source 1](https://github.com/Poseidonas/image-metadata/blob/main/README.md)

### Demo & examples

The README documents eligibility rules, per-field behavior and limits on a batch. Existing manually edited fields remain protected by its stated matching logic. [Source 1](https://github.com/Poseidonas/image-metadata/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/Poseidonas/image-metadata/blob/main/README.md)

1. Review the plugin and prepare a test WordPress installation with a supported configured AI provider.
2. Enable the documented initial limits and choose one image with empty metadata.
3. Check the selected provider's handling of the uploaded or referenced image.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/Poseidonas/image-metadata/blob/main/README.md)

1. Generate one draft description and edit it for the image's purpose in the page.
2. Verify that previously authored metadata stayed intact for a known example.
3. Run a bounded test batch and review accessibility relevance and language before publication.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/Poseidonas/image-metadata/blob/main/README.md)

- **Hardware:** The extension runs with an existing WordPress host and AI provider. The project guides do not give a separate local RAM minimum.
- **Software:** WordPress and its configured AI provider as specified in the project README. Review plugin and site version compatibility.
- **Platforms:** Server-side WordPress plugin with the media-library administration interface. Model availability follows the configured provider.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/Poseidonas/image-metadata/blob/main/LICENSE) [Source 2](https://github.com/Poseidonas/image-metadata/blob/main/README.md)

- **Code:** GPL-2.0-or-later
- **Weights:** The project declares GPL-2.0-or-later. Provider terms and input image rights are separate.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Generation can use the selected provider's quota. WordPress hosting and optional batch work have their own resource costs.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/Poseidonas/image-metadata/blob/main/README.md)

### Limitations

Generic image description can miss the purpose of an image in context. Confirm each important alt text and check automated scope on a small library first. [Source 1](https://github.com/Poseidonas/image-metadata/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/Poseidonas/image-metadata)
- [Documentation](https://github.com/Poseidonas/image-metadata/blob/main/README.md)

## Audio Separator Studio

Audio, music & voice · Machine-assisted spatial sound and surround post · Editing, captions & post-production

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Compare isolated stems from several local models and export selected tracks for sound editing.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/LICENSE)
- **Creative results · documented:** The source lists supported checkpoint families, ensemble settings and WAV/FLAC output. The model benchmark values refer to their cited benchmarks and need separate interpretation. [Source](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The application code is MIT. Selected model implementations and checkpoint files have separate terms. Runs locally once the software and selected weights are available. Ensembling increases compute and I/O. [Source](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)

Checkpoint benchmarks do not guarantee clean separation on a given mix. Compare leakage, channel alignment and distortion before delivery. Source and documentation review.

### How it uses AI

The app wraps several learned source separation and restoration models, including Roformer and Demucs variants. It combines outputs and offers synchronized solo and mute for comparison. [Source](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)

### Introduction

The app wraps several learned source separation and restoration models, including Roformer and Demucs variants. It combines outputs and offers synchronized solo and mute for comparison. [Source 1](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)

### What it is good for

Compare isolated stems from several local models and export selected tracks for sound editing. [Source 1](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)

### Demo & examples

The source lists supported checkpoint families, ensemble settings and WAV/FLAC output. The model benchmark values refer to their cited benchmarks and need separate interpretation. [Source 1](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)

1. Set up the documented Python backend and Electron frontend, including the required media tools.
2. Choose a compatible CPU or CUDA setup and review the exact terms for one selected checkpoint.
3. Open the local interface with a small audio file whose use is authorized.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)

1. Run one model on the passage and listen to the stems in sync.
2. Compare bleed, consonants and transients before considering an ensemble.
3. Export a chosen stem and confirm duration and sample alignment in the destination editor.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)

- **Hardware:** The maintainer describes optional NVIDIA acceleration and a low-VRAM mode aimed at some 4–6 GB cards. This is a scoped configuration claim.
- **Software:** Python 3.10 or 3.11, Node.js 18 or later and the documented runtime tools. GPU routes need the supported CUDA setup.
- **Platforms:** The source documents an Electron frontend with a local backend. Setup and model acceleration should be checked on the target host.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/LICENSE) [Source 2](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)

- **Code:** MIT
- **Weights:** The application code is MIT. Selected model implementations and checkpoint files have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Runs locally once the software and selected weights are available. Ensembling increases compute and I/O.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)

### Limitations

Checkpoint benchmarks do not guarantee clean separation on a given mix. Compare leakage, channel alignment and distortion before delivery. [Source 1](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/AndrewImm-OP/audio-separator-studio)
- [Documentation](https://github.com/AndrewImm-OP/audio-separator-studio/blob/main/README.md)

## Gemini Audio MCP

Audio, music & voice · Spatial audio & volumetric media · Storyboarding, narrative & comics

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Draft a short environmental sound bed through a model-backed audio tool and compare takes in a sound editor.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/LICENSE)
- **Creative results · documented:** The publisher documents audio output examples, provider modes and parameters. Google documents separate models and usage terms for music generation. [Source](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source](https://ai.google.dev/gemini-api/docs/music-generation) [Source](https://ai.google.dev/gemini-api/docs/pricing)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source](https://ai.google.dev/gemini-api/docs/music-generation) [Source](https://ai.google.dev/gemini-api/docs/pricing)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/jxoesneon/gemini-audio-mcp/releases/tag/v0.1.1)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The MCP server is MIT. Gemini and Lyria models, API use and generated-audio terms are separate. Google's pricing documentation describes service and tier differences. Review current model access, generation allowances and cost before production. [Source](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source](https://ai.google.dev/gemini-api/docs/music-generation) [Source](https://ai.google.dev/gemini-api/docs/pricing)

Documentation for a model name does not ensure it is still available for a specific account. Compare actual audio continuity and output metadata. Source and documentation review.

### How it uses AI

The Rust server connects a compatible MCP client to Gemini audio generation services and uses FFmpeg for media handling. The documented workflows include environmental sound and Lyria music. [Source](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source](https://ai.google.dev/gemini-api/docs/music-generation) [Source](https://ai.google.dev/gemini-api/docs/pricing)

### Introduction

The Rust server connects a compatible MCP client to Gemini audio generation services and uses FFmpeg for media handling. The documented workflows include environmental sound and Lyria music. [Source 1](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source 2](https://ai.google.dev/gemini-api/docs/music-generation) [Source 3](https://ai.google.dev/gemini-api/docs/pricing)

### What it is good for

Draft a short environmental sound bed through a model-backed audio tool and compare takes in a sound editor. [Source 1](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source 2](https://ai.google.dev/gemini-api/docs/music-generation) [Source 3](https://ai.google.dev/gemini-api/docs/pricing)

### Demo & examples

The publisher documents audio output examples, provider modes and parameters. Google documents separate models and usage terms for music generation. [Source 1](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source 2](https://ai.google.dev/gemini-api/docs/music-generation) [Source 3](https://ai.google.dev/gemini-api/docs/pricing)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source 2](https://ai.google.dev/gemini-api/docs/music-generation) [Source 3](https://ai.google.dev/gemini-api/docs/pricing)

1. Prepare the documented FFmpeg and package or Rust build route.
2. Connect the server to a compatible MCP client and a provider account with the selected model access.
3. Confirm the intended output format and usage limits for one short sound test.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source 2](https://ai.google.dev/gemini-api/docs/music-generation) [Source 3](https://ai.google.dev/gemini-api/docs/pricing)

1. Ask for one original environmental sound with a clear duration and texture.
2. Compare the resulting takes for unwanted voices, clipped edges and loop compatibility.
3. Export one candidate to a sound editor to check levels and continuity in context.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source 2](https://ai.google.dev/gemini-api/docs/music-generation) [Source 3](https://ai.google.dev/gemini-api/docs/pricing)

- **Hardware:** FFmpeg processing uses local resources. Model inference is hosted and has no documented universal local GPU requirement.
- **Software:** Use FFmpeg and either the published Node package route or the documented Rust build. The generative route needs a supported Gemini or Lyria API configuration.
- **Platforms:** The publisher gives FFmpeg instructions for macOS, Windows and Linux. The supported API features depend on model and account.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/LICENSE) [Source 2](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source 3](https://ai.google.dev/gemini-api/docs/music-generation) [Source 4](https://ai.google.dev/gemini-api/docs/pricing)

- **Code:** MIT
- **Weights:** The MCP server is MIT. Gemini and Lyria models, API use and generated-audio terms are separate.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Google's pricing documentation describes service and tier differences. Review current model access, generation allowances and cost before production.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source 2](https://ai.google.dev/gemini-api/docs/music-generation) [Source 3](https://ai.google.dev/gemini-api/docs/pricing)

### Limitations

Documentation for a model name does not ensure it is still available for a specific account. Compare actual audio continuity and output metadata. [Source 1](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md) [Source 2](https://ai.google.dev/gemini-api/docs/music-generation) [Source 3](https://ai.google.dev/gemini-api/docs/pricing)

### Get the tool

- [Repository](https://github.com/jxoesneon/gemini-audio-mcp)
- [Documentation](https://github.com/jxoesneon/gemini-audio-mcp/blob/main/README.md)

## Stroke2Font

Typography, fonts & layout · Vector glyph synthesis and scene-text editing · Vector graphics, illustration & textures

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Compare stroke reconstruction and learned smoothing on a small set of Chinese glyphs.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/aylqs2025/stroke2font/blob/main/LICENSE)
- **Creative results · documented:** The authors supply a 150-character training and 30-character test split, figures and a checkpoint. The examples cover stroke-level geometry rather than an entire production font. [Source](https://github.com/aylqs2025/stroke2font/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/aylqs2025/stroke2font/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The software is MIT. Check the original glyph dataset, example fonts and checkpoint notices before redistribution or use in a new font. Local inference and training use compute and storage. The available dataset is small. [Source](https://github.com/aylqs2025/stroke2font/blob/main/README.md)

Small experiments do not establish complete script coverage, type metrics, kerning or readability on all rendered characters. Source and documentation review.

### How it uses AI

The project compares interpolation with a DQN that selects stroke transformations and smoothing, plus a genetic search for candidate styles. It exposes training, inference and visualization code. [Source](https://github.com/aylqs2025/stroke2font/blob/main/README.md)

### Introduction

The project compares interpolation with a DQN that selects stroke transformations and smoothing, plus a genetic search for candidate styles. It exposes training, inference and visualization code. [Source 1](https://github.com/aylqs2025/stroke2font/blob/main/README.md)

### What it is good for

Compare stroke reconstruction and learned smoothing on a small set of Chinese glyphs. [Source 1](https://github.com/aylqs2025/stroke2font/blob/main/README.md)

### Demo & examples

The authors supply a 150-character training and 30-character test split, figures and a checkpoint. The examples cover stroke-level geometry rather than an entire production font. [Source 1](https://github.com/aylqs2025/stroke2font/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/aylqs2025/stroke2font/blob/main/README.md)

1. Prepare the Python environment in the documented requirements file and choose a supported PyTorch device.
2. Review the checkpoint and dataset scope, then run the documented inference route on a small provided or original path set.
3. Keep the baseline and learned outputs separate for comparison.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/aylqs2025/stroke2font/blob/main/README.md)

1. Pick a handful of documented sample glyphs or compatible original strokes.
2. Compare the reference and generated curves for corners, joins and overall silhouette.
3. Export the geometry study for visual inspection and check metrics and type conversion separately.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/aylqs2025/stroke2font/blob/main/README.md)

- **Hardware:** The docs include CPU/GPU options. The exact memory and timing requirements for custom data remain unverified.
- **Software:** The source gives Python dependencies, a PyTorch checkpoint, stroke-path JSON and visualization tools.
- **Platforms:** Python research workflow. Compatibility depends on supported PyTorch and plotting packages.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/aylqs2025/stroke2font/blob/main/LICENSE) [Source 2](https://github.com/aylqs2025/stroke2font/blob/main/README.md)

- **Code:** MIT
- **Weights:** The software is MIT. Check the original glyph dataset, example fonts and checkpoint notices before redistribution or use in a new font.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local inference and training use compute and storage. The available dataset is small.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/aylqs2025/stroke2font/blob/main/README.md)

### Limitations

Small experiments do not establish complete script coverage, type metrics, kerning or readability on all rendered characters. [Source 1](https://github.com/aylqs2025/stroke2font/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/aylqs2025/stroke2font)
- [Documentation](https://github.com/aylqs2025/stroke2font/blob/main/README.md)

## Mixfont Python SDK

Typography, fonts & layout · Vector glyph synthesis and scene-text editing · Vector graphics, illustration & textures

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype a custom display font from a written direction or an approved lettering reference.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/mixfont/mixfont-python/blob/main/LICENSE)
- **Creative results · documented:** The publisher documents prompt and image routes, available glyph sets and downloadable font formats. The code is the client integration and the generation takes place at the service. [Source](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source](https://www.mixfont.com/docs) [Source](https://www.mixfont.com/font-generator) [Source](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source](https://www.mixfont.com/docs) [Source](https://www.mixfont.com/font-generator) [Source](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/mixfont/mixfont-python/releases/tag/v0.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The Python SDK is Apache-2.0. Model access and generated font rights follow the publisher's service agreement and job scope. Generation uses the provider's account and plan. Time, character coverage and cost depend on the chosen job. [Source](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source](https://www.mixfont.com/docs) [Source](https://www.mixfont.com/font-generator) [Source](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)

An editable TTF can still need spacing, glyph completion and accessibility review. Check the generated font's terms and actual support for the required script. Source and documentation review.

### How it uses AI

The Apache-licensed Python client submits generation jobs to Mixfont's hosted model and retrieves the resulting TTF. The service also has a sibling JavaScript client. [Source](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source](https://www.mixfont.com/docs) [Source](https://www.mixfont.com/font-generator) [Source](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)

### Introduction

The Apache-licensed Python client submits generation jobs to Mixfont's hosted model and retrieves the resulting TTF. The service also has a sibling JavaScript client. [Source 1](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source 2](https://www.mixfont.com/docs) [Source 3](https://www.mixfont.com/font-generator) [Source 4](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)

### What it is good for

Prototype a custom display font from a written direction or an approved lettering reference. [Source 1](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source 2](https://www.mixfont.com/docs) [Source 3](https://www.mixfont.com/font-generator) [Source 4](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)

### Demo & examples

The publisher documents prompt and image routes, available glyph sets and downloadable font formats. The code is the client integration and the generation takes place at the service. [Source 1](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source 2](https://www.mixfont.com/docs) [Source 3](https://www.mixfont.com/font-generator) [Source 4](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source 2](https://www.mixfont.com/docs) [Source 3](https://www.mixfont.com/font-generator) [Source 4](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)

1. Prepare the documented Python SDK and confirm service account and model access.
2. Choose a documented glyph set and verify the sources and usage terms for an optional reference image.
3. Create a small test generation before integrating the workflow into publishing.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source 2](https://www.mixfont.com/docs) [Source 3](https://www.mixfont.com/font-generator) [Source 4](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)

1. Define a type direction and generate one sample TTF.
2. Install or preview the font in a suitable test application and check needed characters and spacing.
3. Inspect legibility, diacritics and export behavior before shipping the type.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source 2](https://www.mixfont.com/docs) [Source 3](https://www.mixfont.com/font-generator) [Source 4](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)

- **Hardware:** The application is a lightweight client for hosted inference. No standalone generation GPU requirement applies to the client integration.
- **Software:** Python and the published SDK requirements. A service account and network access apply to model generation.
- **Platforms:** The Python SDK is cross-platform where the documented environment is supported. The publisher also maintains a separate server-side JavaScript client.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/mixfont/mixfont-python/blob/main/LICENSE) [Source 2](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source 3](https://www.mixfont.com/docs) [Source 4](https://www.mixfont.com/font-generator) [Source 5](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)

- **Code:** Apache-2.0
- **Weights:** The Python SDK is Apache-2.0. Model access and generated font rights follow the publisher's service agreement and job scope.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Generation uses the provider's account and plan. Time, character coverage and cost depend on the chosen job.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source 2](https://www.mixfont.com/docs) [Source 3](https://www.mixfont.com/font-generator) [Source 4](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)

### Limitations

An editable TTF can still need spacing, glyph completion and accessibility review. Check the generated font's terms and actual support for the required script. [Source 1](https://github.com/mixfont/mixfont-python/blob/main/README.md) [Source 2](https://www.mixfont.com/docs) [Source 3](https://www.mixfont.com/font-generator) [Source 4](https://raw.githubusercontent.com/mixfont/mixfont-js/refs/heads/main/LICENSE)

### Get the tool

- [Repository](https://github.com/mixfont/mixfont-python)
- [Documentation](https://github.com/mixfont/mixfont-python/blob/main/README.md)

## Framegen

Video, animation & film · Browser tools & web media · Editing, captions & post-production

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Compare the perceived motion of an original clip with and without browser frame interpolation.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/MONZikWasTaken/Framegen/blob/main/LICENSE)
- **Creative results · documented:** The author documents browser-specific builds and a compare slider. The output is an interpolated viewing experience for supported video elements. [Source](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/MONZikWasTaken/Framegen/releases/tag/v2.2.0)
- **Independent use · verified:** An independent operator describes fluent interpolated browser playback on an RTX 5070 Ti desktop and reports a separate site-specific capture problem. This is first-hand evidence for playback on that configuration. [Source](https://github.com/MONZikWasTaken/Framegen/issues/51)
- **Models, services and costs · documented:** The code is MIT. The distributed Framegen weights are limited to noncommercial research and personal use. The weight notice also documents uncertainty about downstream teacher and dataset rights. Interpolation uses local GPU compute. There is no documented per-clip model fee. [Source](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md)

Playback quality and factor vary by display and device. Synthetic frames can introduce motion artifacts, and the documented extension does not expose DRM media. Source and documentation review. One user reports smooth desktop results and another describes Steam Deck lag. The maintainer documents later fixes for browser capture and pacing. Current behavior on that handheld remains unverified.

### How it uses AI

The extension uses a compact learned frame interpolator and a WebGPU runtime to synthesize frames in local playback. It exposes a factor and side-by-side comparison. [Source](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md)

### Introduction

The extension uses a compact learned frame interpolator and a WebGPU runtime to synthesize frames in local playback. It exposes a factor and side-by-side comparison. [Source 1](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source 2](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source 3](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source 4](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md)

### What it is good for

Compare the perceived motion of an original clip with and without browser frame interpolation. [Source 1](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source 2](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source 3](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source 4](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md)

### Demo & examples

The author documents browser-specific builds and a compare slider. The output is an interpolated viewing experience for supported video elements. [Source 1](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source 2](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source 3](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source 4](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source 2](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source 3](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source 4](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md)

1. Choose the documented browser extension for a supported device with WebGPU.
2. Check the selected browser and GPU feature support before testing a clip.
3. Open a short original clip in ordinary browser playback and start with a modest factor.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source 2](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source 3](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source 4](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md)

1. Compare views with and without interpolation on a segment with known motion.
2. Watch edges, cuts and cadence under the different playback settings.
3. Record the browser and device conditions if using the comparison to make an editing decision.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source 2](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source 3](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source 4](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md)

- **Hardware:** WebGPU-capable GPU. The author documents that f32 support can be used with reduced performance when the fast shader path is unavailable.
- **Software:** Chrome or Edge 121+ on the documented Windows, Apple Silicon Mac and Linux paths. The source lists Firefox 142 or later on Windows.
- **Platforms:** Browser playback extension, with platform requirements varying by browser. Protected media support depends on the source browser constraints.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/MONZikWasTaken/Framegen/blob/main/LICENSE) [Source 2](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source 3](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source 4](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source 5](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md)

- **Code:** MIT
- **Weights:** The code is MIT. The distributed Framegen weights are limited to noncommercial research and personal use. The weight notice also documents uncertainty about downstream teacher and dataset rights.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Interpolation uses local GPU compute. There is no documented per-clip model fee.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source 2](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source 3](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source 4](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md)

### Limitations

Playback quality and factor vary by display and device. Synthetic frames can introduce motion artifacts, and the documented extension does not expose DRM media. One user reports smooth desktop results and another describes Steam Deck lag. The maintainer documents later fixes for browser capture and pacing. Current behavior on that handheld remains unverified. [Source 1](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md) [Source 2](https://chromewebstore.google.com/detail/framegen-frame-interpolat/hpdpcjakhclhljfdkpjolonjlopbdhfk) [Source 3](https://addons.mozilla.org/firefox/addon/framegen-frame-interpolation/) [Source 4](https://raw.githubusercontent.com/MONZikWasTaken/Framegen/refs/heads/main/WEIGHTS_LICENSE.md) [Source 5](https://github.com/MONZikWasTaken/Framegen/issues/51)

### Get the tool

- [Repository](https://github.com/MONZikWasTaken/Framegen)
- [Documentation](https://github.com/MONZikWasTaken/Framegen/blob/main/README.md)

## Resolve MCP Server

Video, animation & film · Editing, captions & post-production · Motion capture & character animation

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Use AI-assisted frame descriptions or scoped edit requests within a duplicate DaVinci Resolve timeline.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/guycochran/resolve-mcp-server/blob/main/LICENSE)
- **Creative results · documented:** The maintainer documents Windows and macOS runs against specific Resolve Studio and Python versions, with timeline and export checks. It separates checked functions from less-tested native features. [Source](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source](https://www.blackmagicdesign.com/products/davinciresolve)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source](https://www.blackmagicdesign.com/products/davinciresolve)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The bridge is MIT. DaVinci Resolve or Studio and the chosen model/provider each have independent terms. Cost can include Resolve Studio, the agent's plan and optional Moondream API use. Editing and rendering otherwise use workstation resources. [Source](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source](https://www.blackmagicdesign.com/products/davinciresolve)

The bridge documents platform-specific differences across Resolve builds. Check the actual edit, rendered cadence and source rights before final delivery. Source and documentation review.

### How it uses AI

The server connects a model client to the editor's scripting APIs and separately exposes visual-language analysis through Moondream. The model can use frame descriptions and editor state when proposing a cut. [Source](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source](https://www.blackmagicdesign.com/products/davinciresolve)

### Introduction

The server connects a model client to the editor's scripting APIs and separately exposes visual-language analysis through Moondream. The model can use frame descriptions and editor state when proposing a cut. [Source 1](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source 2](https://www.blackmagicdesign.com/products/davinciresolve)

### What it is good for

Use AI-assisted frame descriptions or scoped edit requests within a duplicate DaVinci Resolve timeline. [Source 1](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source 2](https://www.blackmagicdesign.com/products/davinciresolve)

### Demo & examples

The maintainer documents Windows and macOS runs against specific Resolve Studio and Python versions, with timeline and export checks. It separates checked functions from less-tested native features. [Source 1](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source 2](https://www.blackmagicdesign.com/products/davinciresolve)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source 2](https://www.blackmagicdesign.com/products/davinciresolve)

1. Use a supported Resolve installation with scripting enabled and the exact compatible Python runtime.
2. Choose the documented local MCP setup for the editor and connect the intended model client.
3. Confirm the duplicate project's timeline can be inspected before using a mutating edit operation.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source 2](https://www.blackmagicdesign.com/products/davinciresolve)

1. Find a short clip by a scoped visual description or query the selected frame.
2. Ask for a single timeline adjustment and check resulting tracks and clip positions.
3. Verify a small render and save a separate project version for review.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source 2](https://www.blackmagicdesign.com/products/davinciresolve)

- **Hardware:** Resolve and selected analysis models have their own resource requirements. No one GPU or memory minimum is given for the bridge.
- **Software:** The source calls for 64-bit Python 3.10 or later, the Resolve scripting integration and an MCP client. The visual language route needs its separate backend.
- **Platforms:** Windows and macOS have maintainer live-test records. The Linux path is explicitly best effort in the documentation.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/guycochran/resolve-mcp-server/blob/main/LICENSE) [Source 2](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source 3](https://www.blackmagicdesign.com/products/davinciresolve)

- **Code:** MIT
- **Weights:** The bridge is MIT. DaVinci Resolve or Studio and the chosen model/provider each have independent terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Cost can include Resolve Studio, the agent's plan and optional Moondream API use. Editing and rendering otherwise use workstation resources.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source 2](https://www.blackmagicdesign.com/products/davinciresolve)

### Limitations

The bridge documents platform-specific differences across Resolve builds. Check the actual edit, rendered cadence and source rights before final delivery. [Source 1](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md) [Source 2](https://www.blackmagicdesign.com/products/davinciresolve)

### Get the tool

- [Repository](https://github.com/guycochran/resolve-mcp-server)
- [Documentation](https://github.com/guycochran/resolve-mcp-server/blob/main/README.md)

## Video Subtitle Remover Pro

Video, animation & film · VFX, compositing & relighting · Editing, captions & post-production

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Repair an owned video master with an outdated baked-in text overlay and compare the cleaned frame region before delivery.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/LICENSE)
- **Creative results · documented:** The maintainer publishes a Windows example and documents separate CPU and NVIDIA builds. It distinguishes modes that reconstruct background from other frames and modes that synthesize it. [Source](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/SysAdminDoc/VideoSubtitleRemover/releases/tag/v3.42.0)
- **Independent use · verified:** An independent operator reports testing several fill modes on v3.18.1 and shares an output example. Their experience concerns a prior build and a specific source clip. [Source](https://github.com/SysAdminDoc/VideoSubtitleRemover/issues/7)
- **Models, services and costs · documented:** The app code is MIT. OCR and inpainting checkpoints and codecs are separately licensed. Use owned or otherwise rights-cleared video. Processing uses local compute and model storage. The default documented workflow has no required hosted inference fee. [Source](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)

Moving or partially occluded backgrounds may show reconstruction artifacts. Inspect repaired frames and choose another edit when background evidence is inadequate. Source and documentation review. An older comparison reported similar artifacts across selected modes. The maintainer traced this to a conditional fallback and documented a subsequent fix. Compare current output on several difficult frames.

### How it uses AI

The app combines OCR masks and temporal recovery with LaMa and optional video-inpainting paths. It supports tracked and manually reviewed regions for the selected operation. [Source](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)

### Introduction

The app combines OCR masks and temporal recovery with LaMa and optional video-inpainting paths. It supports tracked and manually reviewed regions for the selected operation. [Source 1](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)

### What it is good for

Repair an owned video master with an outdated baked-in text overlay and compare the cleaned frame region before delivery. [Source 1](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)

### Demo & examples

The maintainer publishes a Windows example and documents separate CPU and NVIDIA builds. It distinguishes modes that reconstruct background from other frames and modes that synthesize it. [Source 1](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)

1. Choose the documented CPU or NVIDIA build and review the model notices for the selected mode.
2. Open a copy of a short owned sample and identify the exact region and time span to repair.
3. Choose a documented OCR or manual mask route and review the preview before rendering.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)

1. Inspect the detected mask against all relevant clips, especially after cuts.
2. Render a small range and compare the fill with nearby frames, including moving edges and textures.
3. Keep the original master and caption sidecar before approving a replacement export.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)

- **Hardware:** The author gives Windows build requirements and a CPU path. Its accelerated package targets supported NVIDIA hardware. Test model demands on the target device.
- **Software:** Windows 10 or later in the documented build matrix. The app uses FFmpeg and the selected OCR, inpainting and hardware runtime.
- **Platforms:** Windows CPU and NVIDIA routes are documented. Other hosts need separate evidence.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/LICENSE) [Source 2](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)

- **Code:** MIT
- **Weights:** The app code is MIT. OCR and inpainting checkpoints and codecs are separately licensed. Use owned or otherwise rights-cleared video.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Processing uses local compute and model storage. The default documented workflow has no required hosted inference fee.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)

### Limitations

Moving or partially occluded backgrounds may show reconstruction artifacts. Inspect repaired frames and choose another edit when background evidence is inadequate. An older comparison reported similar artifacts across selected modes. The maintainer traced this to a conditional fallback and documented a subsequent fix. Compare current output on several difficult frames. [Source 1](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md) [Source 2](https://github.com/SysAdminDoc/VideoSubtitleRemover/issues/7)

### Get the tool

- [Repository](https://github.com/SysAdminDoc/VideoSubtitleRemover)
- [Documentation](https://github.com/SysAdminDoc/VideoSubtitleRemover/blob/main/README.md)

## Comet Enhancer

Video, animation & film · Photography, restoration & color · Archives, media restoration & collections

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Make a short comparison pass on faded or compressed footage and review the applicable enhancement model for that material.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/nkeating-cmd/comet-enhancer/blob/main/LICENSE)
- **Creative results · documented:** The source describes an A/B viewer and pipeline options for a range preview, AI upscale and RIFE interpolation. It publishes model-specific terms. [Source](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The code is MIT. The publisher lists two photo/scan upscale weights under CC BY 4.0 and the optional 2xLiveActionV1_SPAN weight under CC BY-NC-SA 4.0. Local use consumes device time and storage. The source documents separate terms for downloaded runtimes, weights and optional plugins. [Source](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)

Upscaling can amplify artifacts or create synthetic detail. The maker publishes a separate noncommercial condition for the optional live-action checkpoint. Source and documentation review.

### How it uses AI

The Windows app links local imaging and video tools with neural upscale, denoise and frame interpolation models. It documents software-only and DirectML workflows. [Source](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)

### Introduction

The Windows app links local imaging and video tools with neural upscale, denoise and frame interpolation models. It documents software-only and DirectML workflows. [Source 1](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)

### What it is good for

Make a short comparison pass on faded or compressed footage and review the applicable enhancement model for that material. [Source 1](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)

### Demo & examples

The source describes an A/B viewer and pipeline options for a range preview, AI upscale and RIFE interpolation. It publishes model-specific terms. [Source 1](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)

1. Prepare the documented Windows, WebView2, FFmpeg and optional DirectML setup.
2. Review the model for the scoped use and note whether its terms permit that use.
3. Open a rights-cleared sample and keep the untreated original available.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)

1. Choose one processing stage and preview a short, visibly damaged region.
2. Compare detail, texture and cadence with the original before combining stages.
3. Export a test file and verify playback, metadata and chosen output format.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)

- **Hardware:** The AI path requires a DirectML-capable GPU in the published configuration. The separate FFmpeg-only path has different resource demands.
- **Software:** Windows 10 or 11 and Edge WebView2. FFmpeg and ffprobe are listed requirements. AI workflows use the documented VapourSynth and vs-mlrt model setup.
- **Platforms:** Windows desktop app. GPU and CPU routes cover different processing steps.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/nkeating-cmd/comet-enhancer/blob/main/LICENSE) [Source 2](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source 3](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)

- **Code:** MIT
- **Weights:** The code is MIT. The publisher lists two photo/scan upscale weights under CC BY 4.0 and the optional 2xLiveActionV1_SPAN weight under CC BY-NC-SA 4.0.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local use consumes device time and storage. The source documents separate terms for downloaded runtimes, weights and optional plugins.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)

### Limitations

Upscaling can amplify artifacts or create synthetic detail. The maker publishes a separate noncommercial condition for the optional live-action checkpoint. [Source 1](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md) [Source 2](https://raw.githubusercontent.com/nkeating-cmd/comet-enhancer/refs/heads/main/THIRD-PARTY-NOTICES.md)

### Get the tool

- [Repository](https://github.com/nkeating-cmd/comet-enhancer)
- [Documentation](https://github.com/nkeating-cmd/comet-enhancer/blob/main/README.md)

## IllusionForge

3D, reconstruction & assets · 3D printing & generative CAD · Semantic scene graphs and reusable 3D objects

First complete Scout guide for this tool.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Discuss a small CAD concept with a model and inspect a SolidWorks feature sequence on a duplicate design.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/YunTaiHua/illusion-forge/blob/main/LICENSE)
- **Creative results · documented:** The publisher describes structured sketch and feature tools, a Windows installer and a sample workflow across conversation, preview and native editing. [Source](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/YunTaiHua/illusion-forge/releases/tag/v0.4.14)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The workbench is MIT. SolidWorks, the model endpoint and any supplied parts or materials retain separate terms. Local modeling can require a SolidWorks license. Agent usage depends on the model account, and previews consume local compute. [Source](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)

AI-generated dimensions and features require direct CAD review. Test file integrity and geometry constraints for a particular handoff. Source and documentation review.

### How it uses AI

The workbench routes a compatible model's scoped CAD requests to a local SolidWorks integration. It includes a visualization canvas and a separate headless preview path. [Source](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)

### Introduction

The workbench routes a compatible model's scoped CAD requests to a local SolidWorks integration. It includes a visualization canvas and a separate headless preview path. [Source 1](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)

### What it is good for

Discuss a small CAD concept with a model and inspect a SolidWorks feature sequence on a duplicate design. [Source 1](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)

### Demo & examples

The publisher describes structured sketch and feature tools, a Windows installer and a sample workflow across conversation, preview and native editing. [Source 1](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)

1. Use the published Windows desktop route or the documented source build.
2. Configure one supported provider and connect an installed compatible SolidWorks host for the actual editing route.
3. Open a duplicate noncritical model and confirm read-only inspection before a patch.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)

1. Request a simple dimensioned sketch or feature and inspect the model's proposed actions.
2. Verify dimensions and feature ordering in SolidWorks after the edit.
3. Compare exported units and geometry with the original before sharing.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)

- **Hardware:** The model provider and installed CAD application have separate hardware needs. A universal minimum for their combined workflow is undocumented.
- **Software:** Windows 10 or 11 on the stated x64/arm64 routes. Native modeling depends on compatible SolidWorks. The source build uses Python and Node.
- **Platforms:** The documented desktop client targets Windows. The CAD scope is determined by the native host and compatible model setup.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/YunTaiHua/illusion-forge/blob/main/LICENSE) [Source 2](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)

- **Code:** MIT
- **Weights:** The workbench is MIT. SolidWorks, the model endpoint and any supplied parts or materials retain separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local modeling can require a SolidWorks license. Agent usage depends on the model account, and previews consume local compute.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)

### Limitations

AI-generated dimensions and features require direct CAD review. Test file integrity and geometry constraints for a particular handoff. [Source 1](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/YunTaiHua/illusion-forge)
- [Documentation](https://github.com/YunTaiHua/illusion-forge/blob/main/README.md)

## Magpie Studio

Video, animation & film · Audio, music & voice · Creative learning & authoring · Node-based motion graphics and procedural handoffs

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Make an original Vietnamese narrated explainer with an editable storyboard and code-rendered scenes.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ThanhLoc1964/magpie-studio/blob/main/LICENSE)
- **Creative results · documented:** The maintainer describes explainer, B-roll and graphical scene modes, with a separate caption and narration workflow. The documented result depends on the chosen language, voice and scene template. [Source](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The source code is MIT. VieNeu-TTS weights, bundled voices, optional hosted inference and input assets have separate terms. The documented local TTS route uses device compute and model storage. Hosted routes depend on service quota and availability. [Source](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)

Vietnamese pronunciation, timing and render performance depend on the selected voice and scene. Confirm the output on a short sample first. Source and documentation review.

### How it uses AI

The studio assembles Remotion scenes around a structured storyboard and can synthesize Vietnamese narration through VieNeu-TTS. The source documents local ONNX and hosted Space routes. [Source](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)

### Introduction

The studio assembles Remotion scenes around a structured storyboard and can synthesize Vietnamese narration through VieNeu-TTS. The source documents local ONNX and hosted Space routes. [Source 1](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)

### What it is good for

Make an original Vietnamese narrated explainer with an editable storyboard and code-rendered scenes. [Source 1](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)

### Demo & examples

The maintainer describes explainer, B-roll and graphical scene modes, with a separate caption and narration workflow. The documented result depends on the chosen language, voice and scene template. [Source 1](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)

1. Use the documented Node and Remotion project setup on a supported host.
2. Choose the documented VieNeu-TTS route and review its model terms and storage requirements.
3. Start from a small original storyboard using the published scene structure.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)

1. Enter a short Vietnamese script and split it into a few scenes.
2. Generate a narration draft with a documented synthetic voice and check sentence timing and pronunciation.
3. Render one short scene and compare captions, motion and audio alignment before building the rest.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)

- **Hardware:** The local TTS path is documented for ONNX CPU. Scene rendering and optional image or motion generation have separate requirements.
- **Software:** Remotion and the project's Node tooling, with an ONNX Runtime or a configured Hugging Face Space for the selected TTS route.
- **Platforms:** The maintainer documents setup paths for Windows, macOS and Linux. Check support for the chosen renderer and model.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/ThanhLoc1964/magpie-studio/blob/main/LICENSE) [Source 2](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)

- **Code:** MIT
- **Weights:** The source code is MIT. VieNeu-TTS weights, bundled voices, optional hosted inference and input assets have separate terms.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** The documented local TTS route uses device compute and model storage. Hosted routes depend on service quota and availability.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)

### Limitations

Vietnamese pronunciation, timing and render performance depend on the selected voice and scene. Confirm the output on a short sample first. [Source 1](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)

### Get the tool

- [Repository](https://github.com/ThanhLoc1964/magpie-studio)
- [Documentation](https://github.com/ThanhLoc1964/magpie-studio/blob/main/README.md)

## AURA Desktop Companion

Accessible media & assistive creation · Accessible live captions and signed media · Interactive, immersive & live media

First Scout guide for a repository created within the current discovery window.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Draft a description of a visual in a window and use optional playback captions while reviewing published media.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/S7GMA/AURA-Companion/blob/master/LICENSE)
- **Creative results · documented:** The publisher documents screen descriptions and playback transcript capture with different backend and platform requirements. The preview demonstrates the interface. [Source](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)
- **Reproducible setup · documented:** The current source describes a setup and first-use route. Independent reproduction remains open. [Source](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · documented:** The desktop app is MIT. Selected checkpoints, embedded libraries and hosted processing are governed separately. Local processing uses device compute. Hosted visual description and transcription use the provider's quota and agreement. [Source](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)

Review the model's picture interpretation and transcript before publishing. Keep capture limited to media you are authorized to share. Source and documentation review.

### How it uses AI

The PySide desktop app sends selected visual context to a configured local or hosted multimodal model. Its Windows audio option can transcribe playback through a supported backend. [Source](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)

### Introduction

The PySide desktop app sends selected visual context to a configured local or hosted multimodal model. Its Windows audio option can transcribe playback through a supported backend. [Source 1](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)

### What it is good for

Draft a description of a visual in a window and use optional playback captions while reviewing published media. [Source 1](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)

### Demo & examples

The publisher documents screen descriptions and playback transcript capture with different backend and platform requirements. The preview demonstrates the interface. [Source 1](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)

### Install

Choose the documented installation route for the platform and workflow. [Source 1](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)

1. Use the documented Windows and Python setup for the full scoped workflow.
2. Choose one compatible local or hosted model backend and check its image and transcription capabilities.
3. Open a nonprivate example window for the first review and confirm the capture selection.
### First project

Start with a small example and inspect the result at each stage. [Source 1](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)

1. Ask for a plain description of the visible elements and their relation to the media task.
2. Check the proposed wording against the image, and compare any generated transcript against the audio.
3. Keep the corrected wording with the media asset if using it in an accessibility draft.
### Hardware & software

Requirements apply to the scoped workflow. [Source 1](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)

- **Hardware:** Local model requirements depend on the backend. The app guide does not give a universal device memory minimum.
- **Software:** Python 3.11 or later according to the publisher, with its Qt dependencies and a compatible selected endpoint.
- **Platforms:** Windows 10/11 is the primary documented route, including playback audio. The source documents a narrower interface build for macOS and Linux.

### License, model weights & costs

The full software grant was reviewed. [Source 1](https://github.com/S7GMA/AURA-Companion/blob/master/LICENSE) [Source 2](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)

- **Code:** MIT
- **Weights:** The desktop app is MIT. Selected checkpoints, embedded libraries and hosted processing are governed separately.
- **Commercial:** Use and redistribution of software follow the reviewed grant. Select weights, services and input or output media according to their separate terms.
- **Cost:** Local processing uses device compute. Hosted visual description and transcription use the provider's quota and agreement.

### Why it merits attention

This assessment is based on the cited sources and disclosed evidence gaps. [Source 1](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)

### Limitations

Review the model's picture interpretation and transcript before publishing. Keep capture limited to media you are authorized to share. [Source 1](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)

### Get the tool

- [Repository](https://github.com/S7GMA/AURA-Companion)
- [Documentation](https://github.com/S7GMA/AURA-Companion/blob/master/README.md)

## Additional open-source AI discoveries

Creative AI relevance and software license screened. Full installation, requirements and quality profiles are pending.

### Pixerate Editor · MIT

Build a browser editing workflow where selected media assets, layer operations and image-generation requests can remain editable.
The repository documents a generation API that maps model capabilities and request planning onto editing jobs and records. It exposes the same editor operations to configured model agents through a tool bridge.
Verify a complete source package, provider adapter and representative output before treating the integration as independently reproducible.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Build a browser editing workflow where selected media assets, layer operations and image-generation requests can remain editable.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Pixerate/editor/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/Pixerate/editor/releases/tag/%40pixerate/editor%400.349.1)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Verify a complete source package, provider adapter and representative output before treating the integration as independently reproducible.

Verify a complete source package, provider adapter and representative output before treating the integration as independently reproducible. Source and documentation review.

- [Official project README and documentation](https://github.com/Pixerate/editor/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/Pixerate/editor/blob/main/LICENSE)
- [Official project release @pixerate/editor@0.349.1](https://github.com/Pixerate/editor/releases/tag/%40pixerate/editor%400.349.1)
### Production House · MIT

Explore a floor-plan-based scene, produce draft room imagery and test a short browser camera route.
The project documents a model agent that reads a plan image and creates room photo drafts, with a separate scene builder and optional WebXR output.
Check floor-plan interpretation, model rights and configuration, and viewer compatibility. Final dimensional and installation evidence is still pending.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Explore a floor-plan-based scene, produce draft room imagery and test a short browser camera route.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/RiyaParikh0112/production-house/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Check floor-plan interpretation, model rights and configuration, and viewer compatibility. Final dimensional and installation evidence is still pending.

Check floor-plan interpretation, model rights and configuration, and viewer compatibility. Final dimensional and installation evidence is still pending. Source and documentation review.

- [Official project README and documentation](https://github.com/RiyaParikh0112/production-house/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/RiyaParikh0112/production-house/blob/main/LICENSE)
### MetalVJ · AGPL-3.0

Explore a source-built stage-visual patch with documented model-agent control surfaces.
The maintainer documents an MCP integration for model agents to manipulate visual effects and loops in the live renderer. Local learned weights are described as absent from the current build.
Check a working external agent path and actual fixture/output compatibility. The pre-alpha release does not establish a bundled model workflow.

### Quality assessment: Experimental

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Explore a source-built stage-visual patch with documented model-agent control surfaces.

Evidence checked: 2026-11-29. No local execution implied.

Why Experimental: The current README explicitly calls the program a pre-alpha and says the actual local AI weights are absent. https://github.com/alonso-leow/MetalVJ/blob/main/README.md

- **Open-source software license · verified:** Read all AGPLv3 clauses and the application appendix, checking the source and network provisions. The full comparison found only HTTPS changes in reference links. [Source](https://github.com/alonso-leow/MetalVJ/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Check a working external agent path and actual fixture/output compatibility. The pre-alpha release does not establish a bundled model workflow.

Check a working external agent path and actual fixture/output compatibility. The pre-alpha release does not establish a bundled model workflow. Source and documentation review.

- [Official project README and documentation](https://github.com/alonso-leow/MetalVJ/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/alonso-leow/MetalVJ/blob/main/LICENSE)
### See2Sound Frontend · MIT

Try the browser handoff from a test video to a contextual audio description.
The software supplies upload and results UI for AI-backed visual-to-audio description. Its documented processing route depends on the separately provided backend.
Confirm backend source and model terms, endpoint configuration and a complete source-to-description reproduction before depending on it.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Try the browser handoff from a test video to a contextual audio description.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ClarAlvez/See2Sound_Frontend/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Confirm backend source and model terms, endpoint configuration and a complete source-to-description reproduction before depending on it.

Confirm backend source and model terms, endpoint configuration and a complete source-to-description reproduction before depending on it. Source and documentation review.

- [Official project README and documentation](https://github.com/ClarAlvez/See2Sound_Frontend/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/ClarAlvez/See2Sound_Frontend/blob/main/LICENSE)
### MediaPipe and React Sign Recognition · MIT

Evaluate a browser gesture-recognition example for a small educational installation using predefined gesture classes.
MediaPipe landmarks and a trained classification route map camera input to predefined gesture labels in a React interface.
Training/data rights, supported gesture classes, reproducibility and real-time recognition across different signers need more evidence.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Evaluate a browser gesture-recognition example for a small educational installation using predefined gesture classes.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/yashviborkar/Sign-Language-Recognition-Using-Mediapipe-and-React.py/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Training/data rights, supported gesture classes, reproducibility and real-time recognition across different signers need more evidence.

Training/data rights, supported gesture classes, reproducibility and real-time recognition across different signers need more evidence. Source and documentation review.

- [Official project README and documentation](https://github.com/yashviborkar/Sign-Language-Recognition-Using-Mediapipe-and-React.py/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/yashviborkar/Sign-Language-Recognition-Using-Mediapipe-and-React.py/blob/main/LICENSE)
### PyTorch Sign Gesture Detector · MIT

Explore a landmark-training workflow for a small camera-based creative interface.
The scripts use MediaPipe normalized hand landmarks and a trained PyTorch classifier to recognize predefined gestures. The source documents training and inference stages.
Check the gesture labels, training examples, webcam conditions and requirements. Continuous sign-language translation has not been established.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Explore a landmark-training workflow for a small camera-based creative interface.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/adwanik20/Real-time-Sign-Language-Detection-using-Mediapipe-and-PyTorch/blob/main/License)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Check the gesture labels, training examples, webcam conditions and requirements. Continuous sign-language translation has not been established.

Check the gesture labels, training examples, webcam conditions and requirements. Continuous sign-language translation has not been established. Source and documentation review.

- [Official project README and documentation](https://github.com/adwanik20/Real-time-Sign-Language-Detection-using-Mediapipe-and-PyTorch/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/adwanik20/Real-time-Sign-Language-Detection-using-Mediapipe-and-PyTorch/blob/main/License)
### FreeCAD AI MCP Server · MIT

Connect a model to a scoped FreeCAD design session and inspect the resulting parametric features.
The code exposes application operations to a configured model through MCP. The maintainer’s source includes an actual FreeCAD-window capture and a design-object example.
Review exact version and platform setup, model permissions and manual dimension checking before using the bridge on a production drawing.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Connect a model to a scoped FreeCAD design session and inspect the resulting parametric features.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/niko1major666/FreeCAD-AI-MCP-Server/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/niko1major666/FreeCAD-AI-MCP-Server/releases/tag/v0.2.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review exact version and platform setup, model permissions and manual dimension checking before using the bridge on a production drawing.

Review exact version and platform setup, model permissions and manual dimension checking before using the bridge on a production drawing. Source and documentation review.

- [Official project README and documentation](https://github.com/niko1major666/FreeCAD-AI-MCP-Server/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/niko1major666/FreeCAD-AI-MCP-Server/blob/main/LICENSE)
- [Official project release v0.2.0](https://github.com/niko1major666/FreeCAD-AI-MCP-Server/releases/tag/v0.2.0)
### Shiguang Home Memory Hall · MIT

Explore a photo-and-oral-history workflow for a family digital booklet.
The project’s Chinese documentation describes model-backed recoloring/restoration, oral-history extraction and spoken narration assembled into a shareable booklet via server functions.
Verify access, cost and data-retention terms for the selected functions/models, and review privacy and source-image rights before submitting private family media.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Explore a photo-and-oral-history workflow for a family digital booklet.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/WsNodeX/shiguang-memory-hall/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/WsNodeX/shiguang-memory-hall/releases/tag/v0.1.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Verify access, cost and data-retention terms for the selected functions/models, and review privacy and source-image rights before submitting private family media.

Verify access, cost and data-retention terms for the selected functions/models, and review privacy and source-image rights before submitting private family media. Source and documentation review.

- [Official project README and documentation](https://github.com/WsNodeX/shiguang-memory-hall/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/WsNodeX/shiguang-memory-hall/blob/main/LICENSE)
- [Official project release v0.1.0](https://github.com/WsNodeX/shiguang-memory-hall/releases/tag/v0.1.0)
### DriftEngine AI Sessions · Apache-2.0

Prototype provider-assisted behaviors for an interactive 3D scene while keeping rendering and simulation responsive.
The engine's TypeScript AI package runs typed tools, context and model-provider sessions outside the frame loop. It can use a deterministic fallback while a model result is pending.
Complete the guide with a specific playable model-backed scene, provider requirements and behavior under different frame and inference budgets.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Prototype provider-assisted behaviors for an interactive 3D scene while keeping rendering and simulation responsive.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Reviewed the complete Apache 2.0 terms, including copyright, patents, distribution and limitations. The appendix includes the project-specific copyright and application notice. Third-party components are scoped separately. [Source](https://github.com/drftrun/driftengine/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/drftrun/driftengine/releases/tag/v4.14.4)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Complete the guide with a specific playable model-backed scene, provider requirements and behavior under different frame and inference budgets.

The engine supports procedural scene creation that is separate from its optional model-backed behavior. Source and documentation review.

- [Official project README and documentation](https://github.com/drftrun/driftengine/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/drftrun/driftengine/blob/main/LICENSE)
- [Published AI package implementation guide](https://raw.githubusercontent.com/drftrun/driftengine/refs/heads/main/packages/ai/README.md)
- [Official project release v4.14.4](https://github.com/drftrun/driftengine/releases/tag/v4.14.4)
### Old Photo AI · MIT

Study a local or notebook-based photo restoration workflow using segmentation, inpainting and colorization.
The app implementation describes segmentation masks and LaMa fill for targeted removal, with DDColor for historic stills. The source publishes Colab and Python paths.
Verify model versions and terms, the current local setup and sample output across noise, damaged regions and original color. Hosted notebook GPU availability has separate constraints.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Study a local or notebook-based photo restoration workflow using segmentation, inpainting and colorization.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/hamzeht1392-ops/Old-Photo-AI/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Verify model versions and terms, the current local setup and sample output across noise, damaged regions and original color. Hosted notebook GPU availability has separate constraints.

The named models have different terms and hardware needs. Source and documentation review.

- [Official project README and documentation](https://github.com/hamzeht1392-ops/Old-Photo-AI/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/hamzeht1392-ops/Old-Photo-AI/blob/main/LICENSE)
### Sidekick · Apache-2.0

Use a camera-aware local model to describe visible details during an on-device visual review.
The mobile app combines live visual and audio context with local model inference and answers questions about the observed scene. The author describes an Android device test.
Check the exact device build, an independently documented descriptive workflow, checkpoint terms and an appropriate export or handoff for captions.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Use a camera-aware local model to describe visible details during an on-device visual review.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/robert-whiteley/sidekick/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Check the exact device build, an independently documented descriptive workflow, checkpoint terms and an appropriate export or handoff for captions.

Android release preparation is documented. iOS support is described as planned. Source and documentation review.

- [Official project README and documentation](https://github.com/robert-whiteley/sidekick/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/robert-whiteley/sidekick/blob/main/LICENSE)
### Nuance Real Subtitle · MIT

Display live bilingual reading support in a permitted web conversation.
The extension adds a subtitle and machine-translation overlay using the platform's own speech transcript and a separately configured browser or translation service.
Check complete platform compatibility, the source service's current access requirements and the local-versus-hosted handling of conversation text.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Display live bilingual reading support in a permitted web conversation.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/youzizzz/nuance-real-subtitle/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Check complete platform compatibility, the source service's current access requirements and the local-versus-hosted handling of conversation text.

Requires the supported third-party conversation site. Its speech recognition, accounts and translation services have separate terms. Source and documentation review.

- [Official project README and documentation](https://github.com/youzizzz/nuance-real-subtitle/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/youzizzz/nuance-real-subtitle/blob/main/LICENSE)
### TxFrames · Apache-2.0

Investigate ONNX-based frame interpolation for a short Windows video edit.
The project supplies a Python application and documents switching between two learned interpolation models on a DirectML path.
Verify the available model files and their terms, a complete installation path and actual slow-motion or frame-rate output on the target device.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Investigate ONNX-based frame interpolation for a short Windows video edit.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Reviewed all Apache License 2.0 conditions including patent and redistribution clauses. The file replaces the stock appendix with its own application notice. The interpolation weights are separately scoped. [Source](https://github.com/TapticDev/TxFrames/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · documented:** Current release notes supply maintenance evidence. Open blockers in the selected workflow still need review. [Source](https://github.com/TapticDev/TxFrames/releases/tag/v1.0.0)
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Verify the available model files and their terms, a complete installation path and actual slow-motion or frame-rate output on the target device.

The documented Windows release and model distribution need confirmation. Source and documentation review.

- [Official project README and documentation](https://github.com/TapticDev/TxFrames/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/TapticDev/TxFrames/blob/main/LICENSE)
- [Official project release v1.0.0](https://github.com/TapticDev/TxFrames/releases/tag/v1.0.0)
### Neural Retargeting · MIT

Study how captured sign-language poses can be retargeted to a visual simulation with a different kinematic structure.
The MIT research implementation uses a learned latent optimization process to retarget input motion. The project documents a Python inference path and simulation experiments.
Review supported input sequences, dataset and checkpoint terms, and a complete export route for digital animation. The documented research uses selected kinematic bodies and configurations.

### Quality assessment: Quality unverified

The reviewed sources establish a creative AI workflow and software license. The checks below describe remaining evidence gaps.

Scope: Study how captured sign-language poses can be retargeted to a visual simulation with a different kinematic structure.

Evidence checked: 2026-11-29. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/0aqz0/neural-retargeting/blob/main/LICENSE)
- **Creative results · unknown:** Scoped creative output review is pending.
- **Reproducible setup · unknown:** Complete installation, platform and first-use review is pending.
- **Maintenance and support · unknown:** Current workflow support and unresolved blockers were not established.
- **Independent use · unknown:** The reviewed project history and bounded issue search leave independent use of this workflow unverified.
- **Models, services and costs · unknown:** Review supported input sequences, dataset and checkpoint terms, and a complete export route for digital animation. The documented research uses selected kinematic bodies and configurations.

The paper and code concern scoped retargeting experiments. Independent usability and animation export remain unverified. Source and documentation review.

- [Official project README and documentation](https://github.com/0aqz0/neural-retargeting/blob/main/README.md)
- [Reviewed software license declaration](https://github.com/0aqz0/neural-retargeting/blob/main/LICENSE)

Source collection completed: 2026-11-29T19:37:40.105631+00:00
Search is a bounded sample. Stars and recent pushes are discovery signals, not verified quality or meaningful upgrades.
