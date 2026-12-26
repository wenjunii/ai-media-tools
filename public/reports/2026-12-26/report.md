# AI Media Scout — 2026-12-26

For a moving photograph, decide what should move first. Cinemagraph can use a text-selected mask to hold a bridge still while the water moves. Photodolly moves the camera instead, estimating depth and filling the background that the move reveals. Check the spaces between railings before you render a loop. For a sound installation, Hearwood lets visitors follow a call back to the five seconds of audio that triggered a tree to grow. DDSP Textures offers a way to study continuous sounds such as rain, with one setup caveat. Its README names a missing P-VAE configuration. The available example targets TexEnv.

Today’s 54 guides include 19 earlier leads and four substantial updates. Traceframe now follows narration with a zoom, ComfyUI AusBoss fixes overwrites when saving lists of clips, SFX Tagger distinguishes intentional sound reuse within a group, and OctopusBridge adds local text recognition for game images. Its new recognition path still needs testing on real games. Another 31 screened tools await full profiles.

I reviewed the complete software license and six quality criteria for all 85 entries without installing or running any of the tools. Lumen and Vesper describe unfinished releases. Quality remains unverified for the other 83. Independent use was unconfirmed for 84. One detailed Kition Film report describes a caption slipping out of sync after a ripple deletion on a specific headless Mac build. Keep a copy and check caption timing after a trim.

The expanded search covered 145 fields, with primary sources beyond GitHub for each. All 1,682 GitHub queries finished, including 89 with limited results. All 113 model tasks responded. Of those, 67 returned no rows and 46 reached the 50-row limit. The supplemented pool contains 82,669 repository candidates and 2,102 model watchlist records. The catalog screen covered 175,246 records, including 17,449 retained from the pilot.

Coverage remains incomplete. Watchlist requests produced 451 HTTP 404 warnings and one evidence request had a connection error. A separate release check left 204 gaps. All 55 Codeberg searches and 45 of 66 GitLab searches were rate limited. Of 225 follow-up GitLab tree requests, 68 returned content. All 56 SourceHut searches returned pages and one separate manual lookup returned HTTP 404. I withheld one candidate that became unavailable on recheck. Unreviewed projects and those with unclear software grants or no documented creative AI use remain outside the edition.

Documentation reviewed today. Tools are not hands-on tested unless explicitly stated. Requirements and performance remain source-specific.

## Coverage

| Field | Finding |
| --- | --- |
| Images & design | Qwen Image Layered separates image components. For a product still, slide the object off its old position and check where the contact shadow ends up. [Source 1](https://huggingface.co/Qwen/Qwen-Image-Layered) [Source 2](https://huggingface.co/docs/diffusers/en/using-diffusers/inpaint) [Source 3](https://huggingface.co/Qwen/Qwen-Image-Edit/blob/main/README.md) |
| Video, animation & film | Wan supports a pair of endpoint frames. Compare the path of a prop between those endpoints with the camera move intended for the shot. [Source 1](https://research.nvidia.com/labs/sil/projects/rover/) [Source 2](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P) [Source 3](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P/raw/main/README.md) |
| Audio, music & voice | The SigSep and Demucs examples divide a song into stems. Solo the accompaniment at a vocal entrance and listen for a faint copy of the singer. [Source 1](https://sigsep.github.io/open-unmix/) [Source 2](https://docs.pytorch.org/audio/main/tutorials/hybrid_demucs_tutorial.html) |
| 3D, reconstruction & assets | TRELLIS.2 infers shape from an image. View the silhouette under plain lighting before relying on texture to carry the shape. [Source 1](https://microsoft.github.io/TRELLIS.2/) [Source 2](https://docs.blender.org/manual/en/latest/compositing/types/filter/denoise.html) |
| Browser tools & web media | ONNX Runtime Web and Transformers.js offer browser inference routes. Measure the time to the first usable prediction separately from subsequent frames. [Source 1](https://onnxruntime.ai/docs/tutorials/web/) [Source 2](https://huggingface.co/docs/transformers.js/) [Source 3](https://huggingface.co/docs/transformers.js/en/guides/webgpu) |
| WebXR, VR & AR | Pair a SplatXR scene with a deliberate hand gesture. Check whether a visitor can cancel the selection when the gesture detector loses tracking. [Source 1](https://splatxr.github.io/index.html) [Source 2](https://ai.google.dev/edge/mediapipe/solutions/vision/gesture_recognizer) |
| Computational art & creative coding | A classifier can drive a sketch. Show the two strongest predictions side by side before mapping either to a visible change. [Source 1](https://www.tensorflow.org/js/tutorials/transfer/image_classification) [Source 2](https://docs.openvino.ai/2024/notebooks/stable-diffusion-v3-with-output.html) |
| Interactive, immersive & live media | OpenVINO shows live pose estimates and ossia supports interactive control. Try mapping elbow height to opacity and record what happens when a performer steps out. [Source 1](https://ossia.io/realtime-ai.html) [Source 2](https://docs.openvino.ai/2024/notebooks/pose-estimation-with-output.html) |
| 3D printing & generative CAD | CAD-Recode describes reconstructing CAD operations. Check the hole diameter and edge thickness against the original before preparing a cutting file. [Source 1](https://cad-recode.github.io/) [Source 2](https://huggingface.co/VAST-AI/TripoSG) [Source 3](https://huggingface.co/VAST-AI/TripoSG/raw/main/README.md) |
| Games & production pipelines | Pixel Art XL can suggest a sprite, while ML-Agents concerns behavior. Test whether the sprite still reads at the scale and speed of a game action. [Source 1](https://huggingface.co/nerijs/pixel-art-xl) [Source 2](https://docs.unity3d.com/Manual/com.unity.ml-agents.html) [Source 3](https://docs.unity3d.com/jp/current/Manual/com.unity.ml-agents.html) [Source 4](https://unity-technologies.github.io/ml-agents/Learning-Environment-Design-Agents/) |
| Motion capture & character animation | Compare an action generated with Kimodo to a captured reference. Inspect both ankles during contact and the direction of the pelvis through a turn. [Source 1](https://research.nvidia.com/labs/sil/projects/kimodo/) [Source 2](https://www.freemocap.org/) [Source 3](https://docs.openvino.ai/2024/notebooks/3D-pose-estimation-with-output.html) |
| Avatars, digital humans & lip sync | LivePortrait transfers expression. A blink and a brief smile give two short checks for eye closure and motion near the corners of the mouth. [Source 1](https://liveportrait.github.io/) [Source 2](https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker/web_js) |
| VFX, compositing & relighting | Kdenlive documents object masks using SAM 2. Start on a clear frame and inspect the matte where the subject passes behind another object. [Source 1](https://ai.meta.com/sam2/) [Source 2](https://docs.kdenlive.org/en/effects_and_filters/video_effects/alpha_mask_keying/object_mask.html) |
| Spatial audio & volumetric media | Neural acoustic fields model sound at different positions. Compare a fixed listener with a moving one while keeping the source in place. [Source 1](https://arxiv.org/abs/2204.00628) |
| Photogrammetry, scanning & neural rendering | Nerfstudio documents custom capture and Splatfacto. Hold back a view of a thin edge to see whether the reconstruction supports that angle. [Source 1](https://docs.nerf.studio/nerfology/methods/splat.html) [Source 2](https://docs.nerf.studio/quickstart/custom_dataset.html) |
| Editing, captions & post-production | The Audacity OpenVINO effects include noise reduction for speech. Compare consonants and room tone before and after processing a short selection. [Source 1](https://www.audacityteam.org/download/openvino/) [Source 2](https://www.audacityteam.org/blog/openvino-ai-effects/) [Source 3](https://docs.kdenlive.org/en/effects_and_filters/speech_to_text.html) |
| Vector graphics, illustration & textures | VectorFusion, SVGDreamer and Chat2SVG take different approaches to SVG generation. Count the paths needed to recolor one object in the result. [Source 1](https://ajayj.com/vectorfusion/) [Source 2](https://ximinng.github.io/SVGDreamer-project/) [Source 3](https://chat2svg.github.io/) |
| Typography, fonts & layout | Learned glyph outlines can be inspected as curves. Try the same stem and counter in adjacent letters to spot inconsistencies. [Source 1](https://arxiv.org/abs/2602.21461) [Source 2](https://xk-huang.github.io/VecGlypher/) |
| Storyboarding, narrative & comics | Use a repeated character from a generated sequence in a Krita storyboard. Check screen direction and costume continuity between panels. [Source 1](https://arxiv.org/abs/2405.01434) [Source 2](https://docs.krita.org/en/reference_manual/dockers/storyboard_docker.html) |
| Creative publishing & presentation | Kraken treats page segmentation and recognition separately. Check the reading order around a sidebar before correcting individual letters. [Source 1](https://kraken.re/main/) |
| Photography, restoration & color | The digiKam image quality scanner can help sort a take. Compare its selections with a manual pass that keeps intentional blur. [Source 1](https://docs.digikam.org/en/maintenance_tools/maintenance_quality.html) [Source 2](https://docs.opencv.org/4.6.0/df/d20/classcv_1_1FaceDetectorYN.html) [Source 3](https://docs.opencv.org/4.x/d0/dd4/tutorial_dnn_face.html) |
| Data art & scientific visualization | TensorBoard’s Embedding Projector displays nearby samples. Select an outlier in a collection of visual references and inspect whether it shares a motif with the nearest group. [Source 1](https://www.tensorflow.org/tensorboard/tensorboard_projector_plugin) [Source 2](https://www.tensorflow.org/tutorials/text/word_embeddings) |
| Physical, robotic & kinetic installations | Wekinator learns mappings from examples. Include a neutral stance in the training set so visitors can pause without continually triggering the installation. [Source 1](https://doc.gold.ac.uk/~mas01rf/Wekinator/) [Source 2](https://doc.gold.ac.uk/~mas01rf/Wekinator/examples/) |
| Performance, projection & stage media | Somax2 supports machine improvisation. Rehearse a short phrase twice and listen for how the response changes when the performer leaves a rest. [Source 1](https://forum.ircam.fr/projects/detail/somax-2/) [Source 2](https://ossia.io/realtime-ai.html) |
| Fashion, textiles & wearable media | AIpparel describes garment generation. Check a sleeve seam against its matching opening before treating the inferred pattern as a construction reference. [Source 1](https://georgenakayama.github.io/AIpparel/) |
| Accessible media & assistive creation | Compare a noScribe transcript with live captions for a rapid speaker change. Mark missing names and overlap for human correction. [Source 1](https://noscribe.de/en/) [Source 2](https://scrybe.cc/) |
| Mobile, edge & on-device creation | MediaPipe documents on-device segmentation and hand tracking. Check how a hand entering a portrait crosses the subject mask when the phone rotates. [Source 1](https://ai.google.dev/edge/mediapipe/solutions/vision/image_segmenter/android) [Source 2](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker/ios) |
| Creative learning & authoring | The ml5.js learning materials make classifier output visible. Ask students to change the background while keeping the subject still and explain the change in confidence. [Source 1](https://ml5js.org/) [Source 2](https://thecodingtrain.com/tracks/ml5js-beginners-guide/) |
| Archives, media restoration & collections | Kraken and Calamari support text recognition. Keep line images alongside recognized text so a reader can check damaged characters. [Source 1](https://kraken.re/main/) [Source 2](https://calamari-ocr.readthedocs.io/en/latest/) |
| Emerging & cross-disciplinary creative AI | OpenStoryline assembles material into a proposed cut. Check the resulting order against the speaker's intended chronology. [Source 1](https://fireredteam.github.io/demos/firered_openstoryline/) |
| Tactile illustration and accessible fabrication | Text-driven tactile graphics can suggest a diagram. Check the separation of neighboring raised lines and review the result with a tactile reader. [Source 1](https://ruihangao.github.io/Text2TactileGraphics/) |
| Editable music notation and tablature from recordings | Basic Pitch produces note events from audio. Keep a copy before quantization to compare the timing of a pickup and a held note. [Source 1](https://basicpitch.spotify.com/) [Source 2](https://registry.npmjs.org/@spotify/basic-pitch) |
| Learned reading order and editable layout reconstruction | eScriptorium and OCR-D separate layout from recognition. Check that an annotation stays next to its intended paragraph after export. [Source 1](https://scripta.gitlab.io/escriptorium/) [Source 2](https://ocr-d.de/en/start) |
| AI material capture and editable PBR maps | Material Palette estimates surface appearance from an image. Rotate the light to see whether a photographed highlight remains fixed in the texture. [Source 1](https://astra-vision.github.io/MaterialPalette/) |
| Comics lettering and localization | Manga OCR reads Japanese text. Save the original bubble and the transcript together so a letterer can revisit small or stylized characters before translation. [Source 1](https://huggingface.co/kha-white/manga-ocr-base) [Source 2](https://huggingface.co/Xenova/nllb-200-distilled-600M) |
| Neural object selection and editing in Gaussian splats | Text-guided selection of a Gaussian scene can isolate a subject. Inspect the mask from a second viewpoint before applying changes. [Source 1](https://arxiv.org/abs/2312.00732) |
| Projection cues and adaptive installation media | Use an OSC monitor between a learned control and a projected cue. Check that returning to neutral releases the cue once. [Source 1](https://ossia.io/realtime-ai.html) [Source 2](https://docs.derivative.ca/OSC) |
| Creative inference across browser and mobile | ExecuTorch describes backend-specific model execution. Check the documented operator support for a speech model before planning a voice installation around a particular device. [Source 1](https://docs.pytorch.org/executorch/stable/backends-overview.html) [Source 2](https://huggingface.co/gallotamas/Kokoro-82M-ExecuTorch) |
| Audio archive restoration and transcription | noScribe can produce a preliminary interview transcript. Keep the source recording and check each speaker boundary against its time reference. [Source 1](https://noscribe.de/en/) |
| AI shot continuity and editable production timelines | Shot transition detection can provide review points. Check a flash and a dissolve separately before using detected boundaries as continuity cues. [Source 1](https://arxiv.org/abs/2008.04838) |
| Learned RAW development and color grading | Greycard describes local RAW editing. Keep an unchanged frame beside the working copy to judge color changes independently of monitor brightness. [Source 1](https://greycard.org/) |
| Browser GPU inference for editable media | Transformers.js documents browser inference using WebGPU. For a background removal preview, inspect individual hairs on a contrasting background at the delivery size. [Source 1](https://huggingface.co/docs/transformers.js/guides/webgpu) [Source 2](https://huggingface.co/spaces/Xenova/remove-background-webgpu) |
| Multilingual narration and editable localization | srt2speech uses subtitle timing for narration. Check whether a Kokoro voice reaches the last syllable before the next cue begins. [Source 1](https://pypi.org/pypi/srt2speech/json) [Source 2](https://huggingface.co/hexgrad/Kokoro-82M) [Source 3](https://huggingface.co/onnx-community/Kokoro-82M-ONNX/blob/main/README.md) |
| Neural line art color and animation cleanup | Reference-based animation colorization can propagate a palette. Check a small enclosed region when the outline opens for one frame. [Source 1](https://arxiv.org/abs/2412.14173) [Source 2](https://olm-rd.github.io/animestyle-colorization-project/) |
| Historical colour reconstruction and grain-aware restoration | Colorization models offer plausible hues for monochrome material. Store the proposal as a separate interpretation and preserve the scan. [Source 1](https://richzhang.github.io/colorization/) [Source 2](https://arxiv.org/abs/1603.08511) |
| Searchable audiovisual archives and machine-assisted finding aids | WISE supports multimodal retrieval. Try two descriptions of the same archival moment and review which clips disappear when the phrasing changes. [Source 1](https://www.robots.ox.ac.uk/~vgg/software/wise/) |
| Learned stereo disparity and depth passes for compositing | Depth Anything and its video counterpart estimate relative depth. Check a fence through several frames before using its edges to drive disparity. [Source 1](https://depth-anything-v2.github.io/) [Source 2](https://videodepthanything.github.io/) |
| Temporal relighting and editable lighting paths | LiveLight demonstrates streaming relighting. Move a light around a face and look at the shadow direction during fast movement. [Source 1](https://living-lighting.github.io/) [Source 2](https://arxiv.org/abs/2608.01771) |
| Optical score recognition and accessible notation | Audiveris recognizes printed notation. Verify slurs, ties and the order of voices with a reader before converting a score for accessibility. [Source 1](https://audiveris.github.io/audiveris/_pages/handbook/) |
| Speaker-aware reframing and interoperable dialogue edits | AutoFlip uses salient regions to guide a crop. When a lecturer points to a slide, check whether the new frame retains the diagram as well as the speaker. [Source 1](https://research.google/blog/autoflip-an-open-source-framework-for-intelligent-video-reframing/) |
| Gesture-driven music and responsive scoring | Matchmaker follows a performance against a score. Map one bar to a visual cue and test the response when the performer repeats it. [Source 1](https://pymatchmaker.readthedocs.io/en/latest/) |
| Object-level editing in spatial sound | NativeFOA demonstrates spatial audio. Compare the listener's view before and after isolating a sound from the mix. [Source 1](https://nativefoa.github.io/) [Source 2](https://arxiv.org/abs/2612.03408) |
| Kinetic typography and motion design | Chorono provides kinetic type examples. Check the readable duration of the longest phrase after any generated keyframes are applied. [Source 1](https://www.chorono.com/kinetic-typography) |
| Machine-assisted discovery in cultural collections | WISE supports search across a collection. Use a stable IIIF reference to preserve the source of each selected image. [Source 1](https://www.robots.ox.ac.uk/~vgg/software/wise/) [Source 2](https://iiif.io/guides/finding_resources/) |
| Accessible cueing and live stage description | A live caption overlay needs enough space for corrections. Rehearse a long name over the brightest stage backdrop and check the revised line. [Source 1](https://scrybe.cc/) |
| Learned inbetweening and stop-motion cleanup | LayerInbetween addresses stroke correspondence under occlusion. Inspect the order of overlapping lines when a hand crosses the face. [Source 1](https://markmohr.github.io/LayerInbetween/) |
| Oral history and underrepresented-language media | A multilingual oral history can change languages within a phrase. Keep uncertain segments linked to the speaker's recording and request a community review. [Source 1](https://arxiv.org/abs/2609.04232) |
| Local photo selection and contact sheets | Facet describes assisted photo organization. Compare two bursts with similar framing to check whether an intentional gesture survives culling. [Source 1](https://ncoevoet.github.io/facet/) |
| Dialogue isolation and multitrack repair | Use the separation examples to locate the dialogue stem. Check whether removing interference also removes a breath or the onset of a word. [Source 1](https://sigsep.github.io/open-unmix/) [Source 2](https://audionaut.audio/) |
| Interactive lighting studies and relighting | Video relighting can help compare possible lighting directions. Track reflected color on a neutral surface as the actor turns. [Source 1](https://arxiv.org/abs/2611.35735) |
| Scene blocking and camera previsualization | Rover explores new viewpoints while retaining interactions. Compare a handoff from both sides of the action before planning pickups. [Source 1](https://research.nvidia.com/labs/sil/projects/rover/) |
| Neural instruments for patching and live sound | DDSP and Neural Amp Modeler address different parts of a signal chain. Preserve a dry performance for matching attack and decay. [Source 1](https://magenta.tensorflow.org/ddsp) [Source 2](https://www.neuralampmodeler.com/) |
| Timing sound effects to picture | MMAudio and FoleyCrafter describe sound matched to picture. Mark the impact frame before comparing the timing of the suggested sounds. [Source 1](https://hkchengrex.com/MMAudio/) [Source 2](https://foleycrafter.github.io/) |
| Pattern recovery for thread and machine embroidery | Embroidery research distinguishes appearance from stitch execution. Review jumps and direction changes in the stitch plan before sending it to a machine. [Source 1](https://arxiv.org/abs/2611.35475) [Source 2](https://inkstitch.org/) |
| Recovering notation from manuscript and print | Audiveris provides an editable recognition workflow. Check the pickup measure against the original before copying bars between parts. [Source 1](https://audiveris.github.io/audiveris/_pages/handbook/) [Source 2](https://audiveris.github.io/audiveris/) |
| Sign language motion for visual storytelling | The sign-language pipeline uses an intermediate representation of motion. Have fluent signers check transitions and facial information against the intended phrase. [Source 1](https://pypi.org/pypi/spoken-to-signed/json) [Source 2](https://pose-format.readthedocs.io/en/latest/) |
| Edge detail in moving cutouts | Compare a tracked Kdenlive mask with a matting result over moving hair. Inspect the edge at playback speed over a different background. [Source 1](https://docs.kdenlive.org/en/effects_and_filters/video_effects/alpha_mask_keying/object_mask.html) [Source 2](https://arxiv.org/abs/2108.11515) |
| Choreography and music-driven motion | EDGE describes editable choreography from music. Mark each foot plant and check it against the beat when editing the movement. [Source 1](https://edge-dance.github.io/) [Source 2](https://midotronn.github.io/MAESTRO/) [Source 3](https://google.github.io/aistplusplus_dataset/) |
| Archival film damage and temporal repair | The old film restoration research combines temporal and spatial information. Compare a scratch with a fine vertical line on a moving costume before accepting a repair. [Source 1](https://www.microsoft.com/en-us/research/publication/bringing-old-films-back-to-life/) |
| Underwater stills and moving image color | UDnet shows underwater restoration examples. Compare a neutral object at two distances before applying one correction to a whole sequence. [Source 1](https://alzayats.github.io/UDnet/) |
| Inferring environment light for virtual sets | DiffusionLight and HoliLight estimate illumination. Compare the dominant highlight on an inserted object with a reflective object in the plate. [Source 1](https://diffusionlight.github.io/) [Source 2](https://lvsn.github.io/HoliLight/) |
| Searching field recordings by sound and description | CLAP relates audio and language. Compare searches for a physical source and its texture to find unexpected candidates for a sound library. [Source 1](https://huggingface.co/laion/clap-htsat-unfused) [Source 2](https://pypi.org/pypi/laion-clap/json) [Source 3](https://huggingface.co/docs/transformers/en/model_doc/clap) |
| Handwriting and historic text for editions | Kraken handles page structure, while TrOCR can work from a handwritten line. Verify column boundaries before comparing recognition errors. [Source 1](https://kraken.re/main/) [Source 2](https://huggingface.co/microsoft/trocr-base-handwritten) |
| Drum performances to editable notation | DrumScript maps percussion to a transcription. Check ghost notes against the waveform before quantizing the part. [Source 1](https://pypi.org/pypi/drumscript/json) [Source 2](https://drumscript.github.io/DrumScript/dev/about.html) |
| Editable image layers and graphic reconstruction | Use the Qwen layer outputs to try two title positions, one behind a foreground figure and one above it. Check semitransparent regions at the edges of the type. [Source 1](https://huggingface.co/Qwen/Qwen-Image-Layered) [Source 2](https://huggingface.co/docs/diffusers/api/pipelines/qwenimage) |
| Guitar and bass recordings to tablature | TART studies guitar techniques and GuitarSet contains annotated performances. Verify slides and repeated pitches against the actual string choice. [Source 1](https://ismir2026program.ismir.net/poster_128.html) [Source 2](https://guitarset.weebly.com/) |
| Nature recording and soundscape annotation | BirdNET Analyzer can suggest regions of interest in a field recording. Retain the habitat sound around each detection and confirm the call by ear. [Source 1](https://birdnet.cornell.edu/analyzer/) [Source 2](https://birdnet-team.github.io/BirdNET-Analyzer/stable/models.html) [Source 3](https://birdnet-team.github.io/birdnet/dev/guides/analyze-recordings.html) |
| Handwriting synthesis and digital brushwork | DP-Font addresses Chinese calligraphic glyph generation. Compare recurring radicals at different sizes for consistency of brush endings. [Source 1](https://www.ijcai.org/proceedings/2024/863) |
| Photographs through glass and reflection separation | Single-image reflection removal can change faint lettering. Compare the processed window with the original around each sign. [Source 1](https://sir2data.github.io/) [Source 2](https://ceciliavision.github.io/project-pages/reflection.html) |
| Panorama editing and immersive backgrounds | PanoDiffusion extends a panorama. Inspect the seam in a spherical viewer and look at vertical lines close to both poles. [Source 1](https://proceedings.iclr.cc/paper_files/paper/2024/hash/bde5704ac61254698db5fcebf3a33f41-Abstract-Conference.html) [Source 2](https://arxiv.org/abs/2307.03177) |
| Lighting design from performance and music | The RPMC-L2 material pairs music and lighting. Mark held cues alongside changes of musical section to compare their timing. [Source 1](https://proceedings.iclr.cc/paper_files/paper/2026/hash/dc48c738d3ef8c81b6e968453a84a819-Abstract-Conference.html) [Source 2](https://huggingface.co/datasets/RS2002/RPMC-L2) |
| Learned garment drape and cloth animation | HOOD studies garment movement. Check a draped edge through a turn and inspect contact with the body before using the motion. [Source 1](https://dolorousrtur.github.io/hood/) |
| Strand reconstruction and procedural hair grooms | SAFE-Hair and CGHair address hair representation. Inspect the hairline close up and check strand placement against the scalp. [Source 1](https://safe-hair.github.io/) [Source 2](https://humansensinglab.github.io/CGHair/) |
| Photographic flare removal and preservation | Flare7K studies nighttime flare removal. Compare the shape of genuine light sources with the artifacts removed around them. [Source 1](https://papers.neurips.cc/paper_files/paper/2022/hash/1909ac72220bf5016b6c93f08b66cf36-Abstract-Datasets_and_Benchmarks.html) [Source 2](https://arxiv.org/abs/2210.06570) |
| Architectural plans and vector tracing | Raster2Seq predicts polygons from floor plans. Check doorway gaps and shared corners before passing outlines to a layout editor. [Source 1](https://cornell-vailab.github.io/Raster2Seq/) |
| Live score following and rehearsal alignment | Matchmaker supports score following. Compare its estimated position with a manually marked entrance after a long pause. [Source 1](https://pymatchmaker.readthedocs.io/en/latest/) |
| Gestural machine learning for musical control | With Wekinator, train several examples of a held pose and a sweeping motion. Listen for jumps in the assigned parameter while moving between them. [Source 1](https://doc.gold.ac.uk/~mas01rf/Wekinator/) [Source 2](https://doc.gold.ac.uk/~mas01rf/Wekinator/examples/) |
| Accessible charts and visual data recovery | DePlot converts chart information into a table. Compare axis units and negative values with the original before using the data in an accessible description. [Source 1](https://huggingface.co/google/deplot) [Source 2](https://maidr.ai/index.html) |
| Automatic video reframing and crop paths | AutoFlip works across shots. Check the cut from a wide view to a close-up at the new aspect ratio for a sudden shift in the viewer’s focus. [Source 1](https://opensource.googleblog.com/2020/02/autoflip-open-source-framework-for.html) |
| Vocal percussion to drum patterns | The beatbox demonstration connects vocal sounds with percussion classes. Check the same rhythm at different distances from the microphone. [Source 1](https://developer.nvidia.com/blog/ai-can-help-anyone-become-a-beatbox-champion/) [Source 2](https://magenta.tensorflow.org/studio/) |
| Typeface retrieval across different scripts | Font recognition and generation solve distinct design problems. Verify the proposed family against sample characters in each target script. [Source 1](https://arxiv.org/abs/2403.06453) [Source 2](https://huggingface.co/ClosedBrain/FontDNA-V2) |
| Temporal outpainting and aspect ratio expansion | Unboxed explores video outpainting. Review the added border where an actor leaves and then reenters the original frame. [Source 1](https://studios.disneyresearch.com/2025/05/23/unboxed-geometrically-and-temporally-consistent-video-outpainting/) [Source 2](https://zhongzero.github.io/OutDreamer/) [Source 3](https://arxiv.org/abs/2409.01055) |
| Learned palette matching and film color transfer | Learned lookup tables can suggest a grade. Watch for a change in a recurring neutral object when cutting between exposures. [Source 1](https://arxiv.org/abs/2009.14468) [Source 2](https://arxiv.org/abs/2204.13983) [Source 3](https://arxiv.org/abs/2303.09170) |
| Learned haptic motion from sound and video | HapticGen explores generating vibration from language. Check the pulse duration and spacing against the musical accent intended for a cue. [Source 1](https://hapticgen.hcitech.org/) |
| Neural binaural rendering for listening installations | Personalized head-related transfer functions address spatial perception. Check front and rear localization for each listener before finalizing a headphone scene. [Source 1](https://arxiv.org/abs/1812.04204) [Source 2](https://arxiv.org/abs/2507.02815) |
| Chord timelines for arranging and rehearsal | The madmom chord features can help prepare a chord sheet. Compare the timing of a suspended chord with the bar line and audition its resolution. [Source 1](https://madmom.readthedocs.io/en/v0.16.1/modules/features/chords.html) [Source 2](https://magic-chords.dev/about) |
| Shadow removal on scanned drawings and printed pages | DocRes addresses uneven document lighting. Compare a fine pencil annotation on both sides of a shadow before running recognition. [Source 1](https://arxiv.org/abs/2405.04408) |
| Motion transfer across dissimilar character rigs | Skeleton-aware networks transfer motion between characters with different joint structures. Check foot contact and reach when adapting a walk to a shorter rig. [Source 1](https://arxiv.org/abs/2005.05732) |
| Temporal consistency and flicker repair | Blind video deflickering uses a neural filter and an approximate atlas of the scene. Compare a moving highlight with a stationary wall to check what the filter removes. [Source 1](https://arxiv.org/abs/2303.08120) |
| Sky replacement and light harmonization | Sky replacement studies address consistency across frames. Check the composited horizon through a pan and compare the reflected sky below it. [Source 1](https://arxiv.org/abs/2010.11800) [Source 2](https://arxiv.org/abs/1903.02582) |
| Sound similarity for sampler libraries | Essentia supplies audio descriptors and models. Audition several nearby results from the same sample search at matched loudness. [Source 1](https://labs.freesound.org/apps/2015/02/01/fsmic.html) |
| Reconstructing editable diagrams for educational graphics | Raster diagram research recovers editable structure. Check crossings and arrowheads before using the recovered connections in an explainer. [Source 1](https://arxiv.org/abs/2607.01102) [Source 2](https://arxiv.org/abs/2604.15332) |
| Recognizing music ornaments and scanned guitar parts | Recognition of ornamented notation needs a check at engraving scale. Inspect the pitch of each grace note and its attachment to the main note. [Source 1](https://arxiv.org/abs/1908.03608) [Source 2](https://arxiv.org/abs/2004.11724) |
| Descriptive audio for sequential art | Comic accessibility research links text and visual description. Check which character speaks first and whether captions give away the next panel. [Source 1](https://arxiv.org/abs/2310.00698) [Source 2](https://arxiv.org/abs/2603.01950) |
| Keyboard fingering from scores and performance video | SMaPE extracts fingering from video. Compare the hand at a thumb crossing with the fingering suggested for the printed score. [Source 1](https://petepiet.github.io/SMaPE/) [Source 2](https://musescore.org/en/project/smart-piano-fingering) |
| Restoring printed halftones and screen dots | Compare a descreened image with the original print at equal size. Check whether a fine fabric texture vanished along with the halftone pattern. [Source 1](https://nikronic.com/projects/deep-halftoning_project/) |
| Recovering stitch programs from fabric images | Neural Inverse Knitting explores recovery of machine instructions from a photograph. Check the inferred stitch repeat against a physical swatch. [Source 1](https://deepknitting.csail.mit.edu/) [Source 2](https://arxiv.org/abs/1902.02752) |
| Reconstructing dialogue cues in silent footage | Visual speech models infer words from lip motion. Preserve uncertain alternatives in a separate transcript and check them against surviving audio. [Source 1](https://huggingface.co/simonlesaumon/lrs3-lipreader-visual-only) [Source 2](https://arxiv.org/abs/2201.02184) |
| Spatializing archive audio for 360 film | Spatial audio generation can estimate directional information. Listen to the center voice both in the spatial mix and after a mono fold-down. [Source 1](https://pedro-morgado.github.io/spatialaudiogen/) [Source 2](https://arxiv.org/abs/1809.02587) |
| Vector tweening and animated stickers | LiveSVG and MG-Gen investigate animated graphics. Inspect a letter counter and a thin stroke at the midpoint of an animated transition. [Source 1](https://arxiv.org/abs/2605.30174) [Source 2](https://arxiv.org/abs/2504.02361) [Source 3](https://arxiv.org/abs/2604.11792) |
| Inferring synthesizer patches from recorded sounds | SpiegeLib includes a sound matching example. Compare the matched patch with the target on both a short and a sustained note. [Source 1](https://spiegelib.github.io/spiegelib/) [Source 2](https://spiegelib.github.io/spiegelib/examples/fm_sound_match_pages/fm_sound_match_genetic.html) [Source 3](https://pypi.org/pypi/spiegelib/json) |
| Synchronizing song lyrics for karaoke and captions | The multilingual lyric alignment models estimate timing for supplied text. Check repeated words against a recording you control before styling a timed text layer. [Source 1](https://huggingface.co/hcX02/echora-mms-300m-multilingual-lyrics-forced-aligner) [Source 2](https://huggingface.co/wellCh4n/lyric-aligner) [Source 3](https://huggingface.co/HyperAGI/HyperSync-420M) |
| From garment photographs to sewing panels | SewFormer and Design2GarmentCode explore pattern creation. Check which edges are intended to join before grading a reconstructed garment. [Source 1](https://sewformer.github.io/) [Source 2](https://style3d.github.io/design2garmentcode/) [Source 3](https://arxiv.org/abs/2405.17609) [Source 4](https://pypi.org/pypi/pygarment/json) |
| Transferring film grain and texture after restoration | Film grain research separates texture from scene content. Inspect a flat patch and a fine edge in motion when matching a replacement shot. [Source 1](https://arxiv.org/abs/2206.07411) [Source 2](https://www.interdigital.com/data_sets/filmgrain-dataset) |
| Reconstructing high-speed video from event streams | Event cameras encode brightness changes over time. Check a reconstruction around a fast moving edge and in a nearly stationary area. [Source 1](https://arxiv.org/abs/1906.07165) [Source 2](https://arxiv.org/abs/2305.06382) [Source 3](https://ercanburak.github.io/HyperE2VID.html) |
| Foot contact inference and motion cleanup for animation | UnderPressure estimates foot contact. Mark the heel strike and toe release before adjusting a sliding foot in a captured walk. [Source 1](https://arxiv.org/abs/2208.04598) [Source 2](https://diglib.eg.org/items/def192e5-ad91-4409-b078-7d564fbaefb5) |
| Separating stars and diffuse nebulosity in astrophotography | Star extraction and background estimation are separate operations. Inspect faint diffuse structures before combining a star layer with the edited field. [Source 1](https://ashishware.com/2023/01/07/starremoval_v3/) [Source 2](https://siril.readthedocs.io/en/stable/processing/graxpert.html) [Source 3](https://graxpert.com/) |
| Transferring a reference mix to multitrack recordings | Diff-MST studies transferring a mix style. Level-match the renders and check the balance of the lead and accompaniment on a quiet passage. [Source 1](https://sai-soum.github.io/projects/diffmst.html) [Source 2](https://pypi.org/pypi/dasp-pytorch/json) |
| Flattening curved pages for facsimile editions | Page dewarping can straighten a bound scan. Compare line endings on either side of the gutter before running OCR. [Source 1](https://arxiv.org/abs/2110.12942) [Source 2](https://huggingface.co/docs/transformers/main/model_doc/uvdoc) [Source 3](https://arxiv.org/abs/2302.02887) [Source 4](https://pypi.org/pypi/flattener-scan/json) |
| Inking rough drawings and separating construction lines | Krita documents its Fast Sketch Cleanup plugin. Keep the rough drawing on a separate layer so deliberate faint marks can be restored. [Source 1](https://krita.org/en/posts/2024/fast_sketch_background/) [Source 2](https://krita.org/en/posts/2025/fsc-plugin-new-version/) |
| Redirecting the eyeline in a recorded conversation | Gaze redirection research targets apparent eye contact. Review a short glance away from the lens to see if the correction removes a meaningful cue. [Source 1](https://arxiv.org/abs/1906.05378) |
| Recovering surface relief from directional lighting | Photometric stereo estimates surface orientation from several illuminations. Test an engraved line by reversing the light direction. [Source 1](https://arxiv.org/abs/2207.11406) [Source 2](https://vision.seas.harvard.edu/qsfs/Data.html) |
| Matching dialogue and Foley to the acoustics of a space | Blind room response estimation uses recorded sound. Audition a short spoken phrase in the suggested space and compare decay at the end of the sentence. [Source 1](https://arxiv.org/abs/2602.09233) [Source 2](https://arxiv.org/abs/2110.04057) [Source 3](https://arxiv.org/abs/2107.07503) [Source 4](https://iver56.github.io/audiomentations/waveform_transforms/apply_impulse_response/) |
| Correcting rolling shutter in moving footage | Deep Shutter Unrolling estimates a displacement field for a rolling-shutter frame. Compare the lean of a doorway at the beginning and end of a pan. [Source 1](https://www.microsoft.com/en-us/research/publication/deep-shutter-unrolling-network/) |
| Art direction of simulated smoke and fluid motion | Neural fluid stylization can change the look of moving smoke. Review whether the original direction of flow survives the texture change. [Source 1](https://arxiv.org/abs/2005.00803) [Source 2](https://cgl.ethz.ch/publications/papers/paperKim20a.php) [Source 3](https://arxiv.org/abs/2312.14635) |
| Shaping dynamics and timing in a scored piano performance | ScorePerformer models expressive piano performance. Compare the timing of a repeated motif and its dynamics across two phrases. [Source 1](https://ismir2023program.ismir.net/poster_183.html) |
| Adjusting sung intonation while preserving vibrato | Diffusion-based pitch correction addresses singing. Compare a held note with the original vibrato before adjusting a whole vocal. [Source 1](https://jhu-lcap.github.io/Diff-Pitcher/) |
| Cleaning noisy path-traced frames before compositing | Blender documents a denoise node using Open Image Denoise. Check a fine reflection in adjacent rendered frames for loss of detail. [Source 1](https://www.openimagedenoise.org/documentation.html) [Source 2](https://docs.blender.org/manual/en/5.1/compositing/types/filter/denoise.html) [Source 3](https://www.openimagedenoise.org/) |
| Changing the timing and touch of a drum pattern | GrooVAE models expressive drum timing. Compare the same MIDI groove before and after processing while listening for displaced ghost notes. [Source 1](https://magenta.tensorflow.org/groovae) [Source 2](https://magenta.tensorflow.org/studio) [Source 3](https://magenta.withgoogle.com/datasets/groove) |
| Generating hand and upper-body gestures from spoken dialogue | EMAGE generates gestures from speech. Check the hands and face together around a pause and at the next stressed word. [Source 1](https://pantomatrix.github.io/EMAGE/) [Source 2](https://arxiv.org/abs/2401.00374) [Source 3](https://duogesture.github.io/DuoGesture/) |
| Locating edits and gradual transitions in finished footage | TransNet V2 proposes shot boundaries. Check a whip pan and a slow fade manually before importing edit points. [Source 1](https://pypi.org/pypi/shot-detection/json) [Source 2](https://pypi.org/pypi/transnetv2-pytorch/json) [Source 3](https://huggingface.co/magnusdtd/TransNetV2) [Source 4](https://www.scenedetect.com/docs/latest/cli.html) |
| Labelling musical sections for cue sheets and edits | The MPS and MLX music analysis packages estimate sections and beats. Check the entrance of a chorus against the proposed downbeat. [Source 1](https://pypi.org/pypi/all-in-one-mps/json) [Source 2](https://pypi.org/pypi/all-in-one-mlx/json) [Source 3](https://pypi.org/pypi/all-in-one/json) [Source 4](https://pypi.org/pypi/song-structure-mcp/json) [Source 5](https://pypi.org/pypi/danceflow-stemlab/json) |
| Restoring bandwidth in field recordings and sound effects | AudioSR predicts missing high frequencies. Compare cymbal decay with a reference and label any synthesized detail in an archival copy. [Source 1](https://audioldm.github.io/audiosr/) [Source 2](https://arxiv.org/abs/2309.07314) [Source 3](https://pypi.org/pypi/audiosr/json) [Source 4](https://racerk.github.io/tt-scale-audiosr/) [Source 5](https://arxiv.org/abs/2508.02391) |
| Splitting ensemble recordings into editable instrument parts | Harmonica and Basic Pitch support different transcription approaches. Verify a line on its own before comparing notes from an overlapping part. [Source 1](https://pypi.org/pypi/harmonica-amt/json) [Source 2](https://arxiv.org/abs/2609.04640) [Source 3](https://basicpitch.spotify.com/) [Source 4](https://arxiv.org/abs/2111.03017) [Source 5](https://storage.googleapis.com/mt3/index.html) [Source 6](https://research.google/pubs/mt3-multi-task-multitrack-music-transcription/) |
| Recovering drawing order from a static handwriting sample | Recovering handwriting trajectories means inferring a sequence of strokes. Mark uncertain pen lifts when animating a static signature sample. [Source 1](https://arxiv.org/abs/2609.02251) [Source 2](https://arxiv.org/abs/2105.11559) [Source 3](https://arxiv.org/abs/1905.06749) |
| Refocusing a shot and controlling artificial lens blur | BokehMe studies rendering out-of-focus regions. Check hair and transparent edges at two different focal distances. [Source 1](https://juewenpeng.github.io/BokehMe/) [Source 2](https://depth-anything-v2.github.io/) |
| Placing a cutout with its contact and cast shadows | SpotLight explores object relighting guided by shadows. Compare the direction of the contact shadow with highlights in the plate. [Source 1](https://lvsn.github.io/spotlight/) [Source 2](https://arxiv.org/abs/2308.09972) [Source 3](https://shilin21.github.io/physical_generation/) |
| Separating microphone spill on a shared recording | The cGANIR examples concern interference between microphones. Audition an isolated track alongside the full ensemble to check for missing attacks. [Source 1](https://listeningtech.github.io/cGANIR/) [Source 2](https://listeningtech.lab.uic.edu/news-stories/bleed-no-more-generative-interference-reduction-for-musical-recordings/) [Source 3](https://tomohikonakamura.github.io/Tomohiko-Nakamura/research/music_bleeding_sound_reduction/) [Source 4](https://maai-kyoto.github.io/MaAI/api/bleed/) |
| Assigning dialogue to the visible speaker | Active speaker methods combine visual and audio evidence. Inspect a two-person overlap before using detections to choose a close-up. [Source 1](https://arxiv.org/abs/2107.06592) [Source 2](https://arxiv.org/abs/2305.12831) [Source 3](https://arxiv.org/abs/2401.12039) [Source 4](https://build.nvidia.com/nvidia/active-speaker-detection/modelcard) |
| Marking possible readings of a damaged inscription | Ithaca predicts missing inscription text. Distinguish the surviving marks from inferred letters in any exhibition graphic. [Source 1](https://deepmind.google/blog/predicting-the-past-with-ithaca/) [Source 2](https://pric.unive.it/projects/pythiaplus/home) [Source 3](https://deepmind.google/blog/restoring-ancient-text-using-deep-learning-a-case-study-on-greek-epigraphy/) |
| Dividing a picture into regions for glass and tile designs | Mosaic and stained glass design require distinct geometry checks. Compare the narrowest piece with the intended size of the finished work. [Source 1](https://geekychris.github.io/tools/stained-glass/) [Source 2](https://arxiv.org/abs/2604.06989) [Source 3](https://ianle.me/projects/photomosaic-generator/) |
| High-speed retiming with event cameras | Time Lens uses events recorded between conventional frames. Check whether a change of direction between two frames is preserved in a slowed shot. [Source 1](https://arxiv.org/abs/2106.07286) [Source 2](https://arxiv.org/abs/2203.17191) |
| Spatial sound field reconstruction | The sound field studies reconstruct a room from sparse microphone samples. Reserve one measured position for comparison when previewing a spatial installation. [Source 1](https://arxiv.org/abs/2001.11263) [Source 2](https://arxiv.org/abs/2402.08904) |
| Localized motion in looping photographs | The University of Washington method animates water and smoke from a still using a motion field. Watch a stationary edge through three repeats to detect drift. [Source 1](https://eulerian.cs.washington.edu/) [Source 2](https://huggingface.co/Lightricks/LTX-2.5-22b-LoRA-Cinemagraph/blob/main/README.md) |
| Neural sound texture synthesis | TexEnv uses shaped noise for continuous textures. Listen for a repetitive pulse in generated rain and compare the rate of individual drops with a cleared reference. [Source 1](https://cordutie.github.io/projects/ddsp_textures.html) [Source 2](https://cordutie.github.io/ddsp_textures/) [Source 3](https://syntex.sonicthings.org/) |

## Search and review counts

145 creative fields; 1682/1682 repository queries attempted; 113/113 model-task queries attempted. 82669 distinct source candidates and 2102 model leads. 54 detailed profiles and 31 additional screened discoveries. Source gaps: 0 failed repository queries, 0 partial repository queries, 89 bounded repository queries, 0 failed model-task queries and 0 web ecosystem gaps. Raw search candidates include duplicates of known tools, excluded projects and projects awaiting review; they are not verified recommendations.

## Research beyond GitHub

- **codeberg** · searched: The TranscribeIt manual documents transcription for live streams and recordings. All 55 Codeberg API searches returned HTTP 429, so repository discovery remained unavailable. [Source](https://codeberg.org/fossiaorg/TranscribeIt/raw/branch/main/README.md)
- **sourcehut** · searched: All 56 SourceHut project searches returned pages. Audio Transcription MCP documents a local speech workflow with an MIT grant. A separate manual lookup returned HTTP 404. [Source](https://git.sr.ht/~ethans/audio-transcription-mcp/blob/HEAD/README.md) [Source](https://git.sr.ht/~ethans/audio-transcription-mcp/blob/HEAD/LICENSE)
- **packages** · searched: Basic Pitch and DrumScript offer routes from recordings to note events. For dialogue, the stable-ts and whisper-timestamped package records describe ways of locating words in a recording. [Source](https://pypi.org/pypi/basic-pitch/json) [Source](https://pypi.org/pypi/stable-ts/json) [Source](https://pypi.org/pypi/whisper-timestamped/json) [Source](https://pypi.org/pypi/drumscript/json)
- **creative-plugins** · searched: Kdenlive documents object masking, Audacity covers assisted audio cleanup and Krita describes cleaning a drawn line. In Blender the denoise step belongs to the image processing pipeline. Inspect edges and timing after each pass. [Source](https://docs.kdenlive.org/en/effects_and_filters/video_effects/alpha_mask_keying/object_mask.html) [Source](https://www.audacityteam.org/download/openvino/) [Source](https://krita.org/en/posts/2024/fast_sketch_background/) [Source](https://docs.blender.org/manual/en/5.1/compositing/types/filter/denoise.html)
- **project-sites** · searched: TRELLIS.2 and SplatXR address object reconstruction and viewing. NativeFOA addresses spatial audio. Use the same listener and camera path when assessing a scene from more than one viewpoint. [Source](https://microsoft.github.io/TRELLIS.2/) [Source](https://splatxr.github.io/index.html) [Source](https://arxiv.org/abs/2312.00732) [Source](https://nativefoa.github.io/) [Source](https://lvsn.github.io/spotlight/)
- **research-code** · searched: Time Lens uses event streams to interpolate movement. The TexDSP research supplies software for sound textures. Review the texture statistics together with the published listening examples. [Source](https://hkchengrex.com/MMAudio/) [Source](https://pantomatrix.github.io/EMAGE/) [Source](https://arxiv.org/abs/2107.06592) [Source](https://arxiv.org/abs/2106.07286) [Source](https://arxiv.org/abs/2203.17191) [Source](https://cordutie.github.io/projects/ddsp_textures.html) [Source](https://cordutie.github.io/ddsp_textures/) [Source](https://syntex.sonicthings.org/)
- **international** · searched: Manga OCR documents Japanese text recognition. Multilingual word alignment and the restoration of Greek inscriptions pose different problems. Check timing or missing letters with a reader familiar with the language. [Source](https://huggingface.co/kha-white/manga-ocr-base) [Source](https://pypi.org/pypi/srt2speech/json) [Source](https://huggingface.co/hexgrad/Kokoro-82M) [Source](https://huggingface.co/hcX02/echora-mms-300m-multilingual-lyrics-forced-aligner) [Source](https://deepmind.google/blog/predicting-the-past-with-ithaca/)
- **gitlab** · searched: A University of Luxembourg tutorial uses speech recognition for transcription. The searches returned 396 distinct public project paths across 21 successful requests, with five pages at the 50-result limit. Another 45 searches were rate limited, including on retry. Of 225 project tree lookups, 68 returned content. [Source](https://gitlab.com/uniluxembourg/c2dh/u-core/speech-to-text-recognition-and-transcription-criticism/-/raw/main/README.md)

## Collection limitations

- images: bounded or incomplete query: topic:diffusion is:public fork:false archived:false (1000 of 1666 matches sampled)
- images: bounded or incomplete query: AI image generation pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 1859 matches sampled)
- images: bounded or incomplete query: AI image generation created:>=2026-11-26 is:public fork:false archived:false (900 of 906 matches sampled)
- images: bounded or incomplete query: AI image generation is:public fork:false archived:false (1000 of 17463 matches sampled)
- video: bounded or incomplete query: AI video pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 23837 matches sampled)
- video: bounded or incomplete query: AI video created:>=2026-11-26 is:public fork:false archived:false (1000 of 16621 matches sampled)
- video: bounded or incomplete query: AI video is:public fork:false archived:false (1000 of 117952 matches sampled)
- video: bounded or incomplete query: topic:video-generation pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 3122 matches sampled)
- video: bounded or incomplete query: topic:video-generation created:>=2026-11-26 is:public fork:false archived:false (1000 of 1493 matches sampled)
- video: bounded or incomplete query: topic:video-generation is:public fork:false archived:false (1000 of 7576 matches sampled)
- audio: bounded or incomplete query: topic:music-generation is:public fork:false archived:false (1000 of 1726 matches sampled)
- audio: bounded or incomplete query: AI audio pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 5672 matches sampled)
- audio: bounded or incomplete query: AI audio created:>=2026-11-26 is:public fork:false archived:false (1000 of 3227 matches sampled)
- audio: bounded or incomplete query: AI audio is:public fork:false archived:false (699 of 34799 matches sampled)
- 3d: bounded or incomplete query: 3D generation pushed:>=2026-11-26 is:public fork:false archived:false (699 of 873 matches sampled)
- 3d: bounded or incomplete query: 3D generation created:>=2026-11-26 is:public fork:false archived:false (399 of 446 matches sampled)
- 3d: bounded or incomplete query: 3D generation is:public fork:false archived:false (1000 of 6787 matches sampled)
- 3d: bounded or incomplete query: topic:3d-reconstruction pushed:>=2026-11-26 is:public fork:false archived:false (500 of 521 matches sampled)
- 3d: bounded or incomplete query: topic:3d-reconstruction is:public fork:false archived:false (1000 of 2553 matches sampled)
- web: bounded or incomplete query: topic:webgpu pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 2249 matches sampled)
- web: bounded or incomplete query: topic:webgpu created:>=2026-11-26 is:public fork:false archived:false (900 of 968 matches sampled)
- web: bounded or incomplete query: topic:webgpu is:public fork:false archived:false (1000 of 5240 matches sampled)
- xr: bounded or incomplete query: AI WebXR is:public fork:false archived:false (199 of 263 matches sampled)
- xr: bounded or incomplete query: AI VR is:public fork:false archived:false (1000 of 3548 matches sampled)
- computational: bounded or incomplete query: AI creative coding is:public fork:false archived:false (1000 of 1206 matches sampled)
- computational: bounded or incomplete query: topic:generative-art pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 1845 matches sampled)
- computational: bounded or incomplete query: topic:generative-art created:>=2026-11-26 is:public fork:false archived:false (1000 of 1035 matches sampled)
- computational: bounded or incomplete query: topic:generative-art is:public fork:false archived:false (1000 of 6190 matches sampled)
- fabrication: bounded or incomplete query: AI CAD pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 1497 matches sampled)
- fabrication: bounded or incomplete query: AI CAD is:public fork:false archived:false (1000 of 4850 matches sampled)
- gaming: bounded or incomplete query: AI blender pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 1352 matches sampled)
- gaming: bounded or incomplete query: AI blender created:>=2026-11-26 is:public fork:false archived:false (1000 of 1008 matches sampled)
- gaming: bounded or incomplete query: AI blender is:public fork:false archived:false (1000 of 3315 matches sampled)
- motion: bounded or incomplete query: motion generation is:public fork:false archived:false (1000 of 1812 matches sampled)
- avatars: bounded or incomplete query: AI avatar pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 1082 matches sampled)
- avatars: bounded or incomplete query: AI avatar is:public fork:false archived:false (1000 of 7212 matches sampled)
- avatars: bounded or incomplete query: lip sync is:public fork:false archived:false (1000 of 3315 matches sampled)
- capture: bounded or incomplete query: topic:gaussian-splatting created:>=2026-11-26 is:public fork:false archived:false (200 of 209 matches sampled)
- capture: bounded or incomplete query: topic:gaussian-splatting is:public fork:false archived:false (1000 of 1490 matches sampled)
- capture: bounded or incomplete query: neural reconstruction is:public fork:false archived:false (1000 of 1458 matches sampled)
- editing: bounded or incomplete query: AI video editing pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 2047 matches sampled)
- editing: bounded or incomplete query: AI video editing created:>=2026-11-26 is:public fork:false archived:false (1000 of 1400 matches sampled)
- editing: bounded or incomplete query: AI video editing is:public fork:false archived:false (1000 of 6271 matches sampled)
- editing: bounded or incomplete query: AI subtitle is:public fork:false archived:false (1000 of 2979 matches sampled)
- vector: bounded or incomplete query: AI SVG pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 1292 matches sampled)
- vector: bounded or incomplete query: AI SVG is:public fork:false archived:false (1000 of 3337 matches sampled)
- typography: bounded or incomplete query: AI typography is:public fork:false archived:false (1000 of 1096 matches sampled)
- storytelling: bounded or incomplete query: AI storyboard is:public fork:false archived:false (1000 of 2856 matches sampled)
- storytelling: bounded or incomplete query: AI comic is:public fork:false archived:false (1000 of 3576 matches sampled)
- publishing: bounded or incomplete query: AI presentation pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 1367 matches sampled)
- publishing: bounded or incomplete query: AI presentation is:public fork:false archived:false (1000 of 10309 matches sampled)
- publishing: bounded or incomplete query: AI publishing pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 1266 matches sampled)
- publishing: bounded or incomplete query: AI publishing is:public fork:false archived:false (1000 of 5387 matches sampled)
- photography: bounded or incomplete query: AI colorization is:public fork:false archived:false (1000 of 5610 matches sampled)
- visualization: bounded or incomplete query: AI visualization pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 3641 matches sampled)
- visualization: bounded or incomplete query: AI visualization created:>=2026-11-26 is:public fork:false archived:false (1000 of 2085 matches sampled)
- visualization: bounded or incomplete query: AI visualization is:public fork:false archived:false (1000 of 42580 matches sampled)
- visualization: bounded or incomplete query: AI data art pushed:>=2026-11-26 is:public fork:false archived:false (99 of 102 matches sampled)
- visualization: bounded or incomplete query: AI data art is:public fork:false archived:false (1000 of 1135 matches sampled)
- performance: bounded or incomplete query: AI live visuals is:public fork:false archived:false (1000 of 1065 matches sampled)
- education: bounded or incomplete query: AI explainer pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 9624 matches sampled)
- education: bounded or incomplete query: AI explainer created:>=2026-11-26 is:public fork:false archived:false (1000 of 6927 matches sampled)
- education: bounded or incomplete query: AI explainer is:public fork:false archived:false (1000 of 51694 matches sampled)
- frontier: bounded or incomplete query: AI creative tools is:public fork:false archived:false (1000 of 2385 matches sampled)
- frontier: bounded or incomplete query: AI multimedia is:public fork:false archived:false (1000 of 1366 matches sampled)
- images: bounded or incomplete query: AI photo editor is:public fork:false archived:false (299 of 1327 matches sampled)
- video: bounded or incomplete query: AI video editor pushed:>=2026-11-26 is:public fork:false archived:false (1000 of 1571 matches sampled)
- video: bounded or incomplete query: AI video editor created:>=2026-11-26 is:public fork:false archived:false (1000 of 1050 matches sampled)
- video: bounded or incomplete query: AI video editor is:public fork:false archived:false (1000 of 4775 matches sampled)
- audio: bounded or incomplete query: AI audio tools is:public fork:false archived:false (1000 of 2689 matches sampled)
- 3d: bounded or incomplete query: 3D Gaussian splatting is:public fork:false archived:false (1000 of 3427 matches sampled)
- audio: bounded or incomplete query: music generation is:public fork:false archived:false (1000 of 8816 matches sampled)
- audio: bounded or incomplete query: voice conversion is:public fork:false archived:false (1000 of 2569 matches sampled)
- video: bounded or incomplete query: AI video pushed:2026-12-20..2026-12-26 is:public fork:false archived:false (1000 of 8404 matches sampled)
- video: bounded or incomplete query: AI video created:2026-12-20..2026-12-26 is:public fork:false archived:false (1000 of 3892 matches sampled)
- video: bounded or incomplete query: AI video created:2026-11-01..2026-11-30 is:public fork:false archived:false (1000 of 12361 matches sampled)
- video: bounded or incomplete query: topic:video-generation pushed:2026-12-20..2026-12-26 is:public fork:false archived:false (1000 of 1425 matches sampled)
- video: bounded or incomplete query: topic:video-generation created:2026-11-01..2026-11-30 is:public fork:false archived:false (1000 of 1132 matches sampled)
- audio: bounded or incomplete query: AI audio pushed:2026-12-20..2026-12-26 is:public fork:false archived:false (1000 of 2183 matches sampled)
- audio: bounded or incomplete query: AI audio created:2026-11-01..2026-11-30 is:public fork:false archived:false (1000 of 2421 matches sampled)
- web: bounded or incomplete query: topic:webgpu pushed:2026-12-20..2026-12-26 is:public fork:false archived:false (1000 of 1231 matches sampled)
- xr: bounded or incomplete query: AI VR created:2026-11-01..2026-11-30 is:public fork:false archived:false (247 of 248 matches sampled)
- editing: bounded or incomplete query: AI video editing created:2026-11-01..2026-11-30 is:public fork:false archived:false (1000 of 1015 matches sampled)
- visualization: bounded or incomplete query: AI visualization pushed:2026-12-20..2026-12-26 is:public fork:false archived:false (1000 of 1171 matches sampled)
- visualization: bounded or incomplete query: AI visualization created:2026-11-01..2026-11-30 is:public fork:false archived:false (1000 of 1713 matches sampled)
- education: bounded or incomplete query: AI explainer pushed:2026-12-20..2026-12-26 is:public fork:false archived:false (1000 of 2578 matches sampled)
- education: bounded or incomplete query: AI explainer created:2026-12-20..2026-12-26 is:public fork:false archived:false (1000 of 1244 matches sampled)
- education: bounded or incomplete query: AI explainer created:2026-11-01..2026-11-30 is:public fork:false archived:false (299 of 4867 matches sampled)
- images: bounded or incomplete query: AI photo editor created:2026-11-01..2026-11-30 is:public fork:false archived:false (99 of 152 matches sampled)
- Recorded 452 repository-source warning records during candidate checks. Project-level details are in the local research log.

## Cinemagraph

Localized motion in looping photographs · Motion capture & character animation · Images & design

First detailed guide in this library.

### Quality assessment: Quality unverified

A semantic mask can include reflections on the underside of the bridge. Paint out those pixels before rendering. The motion effect itself uses periodic functions.

Scope: Keep a stone bridge still while animating the water below it for a looping projection.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read the entire Apache License 2.0, including the copyright and patent grants, license and notice retention, modifications, warranty disclaimer, liability limits and the project-specific copyright notice. [Source](https://github.com/glb99/cinemagraph/blob/main/LICENSE) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/licenses/ffmpeg/COPYING.GPLv3) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/licenses/ffmpeg/README.md) [Source](https://huggingface.co/CIDAS/clipseg-rd64-refined)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/glb99/cinemagraph/blob/main/README.md)
- **Reproducible setup · documented:** The CLI uses uv. The separate CLIPSeg service specifies Python 3.10 to below 3.13 and uses Transformers. The browser interface needs a build or Docker. Reproduction unconfirmed. [Source](https://github.com/glb99/cinemagraph/blob/main/README.md) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/pyproject.toml) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/pyproject.toml)
- **Maintenance and support · documented:** Revision dated 2026-08-23. Ongoing support is unconfirmed. [Source](https://github.com/glb99/cinemagraph/releases/tag/v0.2.0) [Source](https://github.com/glb99/cinemagraph/commit/967429e99262db74f14b39494a53101f58300b27)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The reviewed CLIPSeg card lists Apache 2.0. The bundled FFmpeg build carries separate GPLv3 terms. Keep its source notice when distributing the container. Optional hosted generation may incur charges. [Source](https://github.com/glb99/cinemagraph/blob/main/README.md) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/scripts/generate-client.sh) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/src/assembly/audio_track.py) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/pyproject.toml) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/app.py) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/pyproject.toml) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/licenses/ffmpeg/COPYING.GPLv3) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/licenses/ffmpeg/README.md) [Source](https://huggingface.co/CIDAS/clipseg-rd64-refined)

A semantic mask can include reflections on the underside of the bridge. Paint out those pixels before rendering. The motion effect itself uses periodic functions. Source review only. We did not install or run it.

### How it uses AI

The optional CLIPSeg service turns a text description into a mask. A separate procedural renderer uses that mask to leave part of a picture still while moving the rest. [Source](https://github.com/glb99/cinemagraph/blob/main/README.md) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/scripts/generate-client.sh) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/src/assembly/audio_track.py) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/pyproject.toml) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/app.py) [Source](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/pyproject.toml) [Source](https://huggingface.co/CIDAS/clipseg-rd64-refined)

### Introduction

The optional CLIPSeg service turns a text description into a mask. A separate procedural renderer uses that mask to leave part of a picture still while moving the rest. [Source 1](https://github.com/glb99/cinemagraph/blob/main/README.md) [Source 2](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/scripts/generate-client.sh) [Source 3](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/src/assembly/audio_track.py) [Source 4](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/pyproject.toml) [Source 5](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/app.py) [Source 6](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/pyproject.toml) [Source 7](https://huggingface.co/CIDAS/clipseg-rd64-refined)

### What it is good for

Keep a stone bridge still while animating the water below it for a looping projection. [Source 1](https://github.com/glb99/cinemagraph/blob/main/README.md) [Source 2](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/scripts/generate-client.sh) [Source 3](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/src/assembly/audio_track.py) [Source 4](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/pyproject.toml) [Source 5](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/app.py) [Source 6](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/pyproject.toml) [Source 7](https://huggingface.co/CIDAS/clipseg-rd64-refined)

### Demo & examples

Suggested exercise, untested. Compare a manually painted mask with the predicted mask at a thin object crossing the waterline. [Source 1](https://github.com/glb99/cinemagraph/blob/main/README.md) [Source 2](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/scripts/generate-client.sh) [Source 3](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/src/assembly/audio_track.py) [Source 4](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/pyproject.toml) [Source 5](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/app.py) [Source 6](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/pyproject.toml) [Source 7](https://huggingface.co/CIDAS/clipseg-rd64-refined)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/glb99/cinemagraph/blob/main/README.md) [Source 2](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/scripts/generate-client.sh) [Source 3](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/src/assembly/audio_track.py) [Source 4](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/pyproject.toml) [Source 5](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/app.py) [Source 6](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/pyproject.toml) [Source 7](https://huggingface.co/CIDAS/clipseg-rd64-refined)

1. Use Python 3.11 or newer and the publisher’s uv sync setup for the CLI.
2. For text masks start the separate machine-learning service with the documented Docker Compose ml profile. Check the service status before preparing a large image.
### First project

Use a copy of cleared material. [Source 1](https://github.com/glb99/cinemagraph/blob/main/README.md) [Source 2](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/scripts/generate-client.sh) [Source 3](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/src/assembly/audio_track.py) [Source 4](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/app.py) [Source 5](https://huggingface.co/CIDAS/clipseg-rd64-refined)

1. Submit a copy of a photograph and a short region description to the semantic mask endpoint. Inspect the boundary at the bridge and save a white-on-black mask.
2. Use the mask with the from-photo command and a ripple effect. Play the export twice to inspect the join.
### Hardware & software

Setup requirements [Source 1](https://github.com/glb99/cinemagraph/blob/main/README.md) [Source 2](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/scripts/generate-client.sh) [Source 3](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/src/assembly/audio_track.py) [Source 4](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/pyproject.toml) [Source 5](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/app.py) [Source 6](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/pyproject.toml) [Source 7](https://huggingface.co/CIDAS/clipseg-rd64-refined)

- **Hardware:** The publisher runs CLIPSeg on CPU. The approximately 577 MB service figure is not a complete host memory or storage minimum. Check the selected renderer separately.
- **Software:** The CLI uses uv. The separate CLIPSeg service specifies Python 3.10 to below 3.13 and uses Transformers. The browser interface needs a build or Docker.
- **Platforms:** See the documented scope for Browser.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/glb99/cinemagraph/blob/main/LICENSE) [Source 2](https://github.com/glb99/cinemagraph/blob/main/README.md) [Source 3](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/scripts/generate-client.sh) [Source 4](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/src/assembly/audio_track.py) [Source 5](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/pyproject.toml) [Source 6](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/app.py) [Source 7](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/pyproject.toml) [Source 8](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/licenses/ffmpeg/COPYING.GPLv3) [Source 9](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/licenses/ffmpeg/README.md) [Source 10](https://huggingface.co/CIDAS/clipseg-rd64-refined)

- **Code:** Apache-2.0
- **Weights:** The reviewed CLIPSeg card lists Apache 2.0. The bundled FFmpeg build carries separate GPLv3 terms. Keep its source notice when distributing the container. Optional hosted generation may incur charges.
- **Commercial:** Review notice, change and patent terms before distribution. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A semantic mask can include reflections on the underside of the bridge. Paint out those pixels before rendering. The motion effect itself uses periodic functions. [Source 1](https://github.com/glb99/cinemagraph/blob/main/README.md) [Source 2](https://github.com/glb99/cinemagraph/releases/tag/v0.2.0) [Source 3](https://github.com/glb99/cinemagraph/commit/967429e99262db74f14b39494a53101f58300b27)

### Limitations

A semantic mask can include reflections on the underside of the bridge. Paint out those pixels before rendering. The motion effect itself uses periodic functions. [Source 1](https://github.com/glb99/cinemagraph/blob/main/README.md) [Source 2](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/scripts/generate-client.sh) [Source 3](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/src/assembly/audio_track.py) [Source 4](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/pyproject.toml) [Source 5](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/app.py) [Source 6](https://github.com/glb99/cinemagraph/blob/967429e99262db74f14b39494a53101f58300b27/machine-learning/pyproject.toml) [Source 7](https://huggingface.co/CIDAS/clipseg-rd64-refined)

### Get the tool

- [Repository](https://github.com/glb99/cinemagraph)
- [Documentation](https://github.com/glb99/cinemagraph/blob/main/README.md)

## DDSP Textures

Neural sound texture synthesis · Audio, music & voice · Neural instruments for patching and live sound

First detailed guide in this library.

### Quality assessment: Quality unverified

The README points to an absent P-VAE configuration. The available example and current main.py entry point target TexEnv. The authors report mixed resynthesis results.

Scope: Prototype continuous environmental sound for an installation from original rain or river recordings.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/cordutie/ddsp_textures/blob/main/LICENSE)
- **Creative results · documented:** The publisher offers resynthesis comparisons and reports mixed outcomes across texture types. These examples do not resolve performance on an unfamiliar recording. [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/experiments/resynthesis.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/signal_processors/synthesizers.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/requirements.txt) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/main.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/architectures/DDSP.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/examples/config_template_subenv.json) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/training/wrapper.py) [Source](https://cordutie.github.io/projects/ddsp_textures.html) [Source](https://cordutie.github.io/ddsp_textures/)
- **Reproducible setup · unknown:** Python, PyTorch, torchaudio, NumPy and librosa. The trainer selects CUDA if available and otherwise selects CPU. Full reproduction remains unresolved. [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/experiments/resynthesis.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/signal_processors/synthesizers.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/requirements.txt) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/main.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/architectures/DDSP.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/examples/config_template_subenv.json) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/training/wrapper.py) [Source](https://cordutie.github.io/projects/ddsp_textures.html) [Source](https://cordutie.github.io/ddsp_textures/)
- **Maintenance and support · documented:** Revision dated 2025-09-01. Ongoing support is unconfirmed. [Source](https://github.com/cordutie/ddsp_textures/commit/8471e1ba16ba5796e3080004627d45da4c323566)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The MIT code grant does not establish rights to the supplied recordings or learned checkpoints. Budget for local compute and use your own source material. [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/experiments/resynthesis.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/signal_processors/synthesizers.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/requirements.txt) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/main.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/architectures/DDSP.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/examples/config_template_subenv.json) [Source](https://cordutie.github.io/projects/ddsp_textures.html) [Source](https://cordutie.github.io/ddsp_textures/) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/training/wrapper.py)

The README points to an absent P-VAE configuration. The available example and current main.py entry point target TexEnv. The authors report mixed resynthesis results. Source review only. We did not install or run it.

### How it uses AI

The TexEnv training path learns to shape filtered noise with envelopes so that its statistics resemble a recorded texture. [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/experiments/resynthesis.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/signal_processors/synthesizers.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/requirements.txt) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/main.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/architectures/DDSP.py) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/examples/config_template_subenv.json) [Source](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/training/wrapper.py) [Source](https://cordutie.github.io/projects/ddsp_textures.html) [Source](https://cordutie.github.io/ddsp_textures/)

### Introduction

The TexEnv training path learns to shape filtered noise with envelopes so that its statistics resemble a recorded texture. [Source 1](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source 2](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/experiments/resynthesis.py) [Source 3](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/signal_processors/synthesizers.py) [Source 4](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/requirements.txt) [Source 5](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/main.py) [Source 6](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/architectures/DDSP.py) [Source 7](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/examples/config_template_subenv.json) [Source 8](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/training/wrapper.py) [Source 9](https://cordutie.github.io/projects/ddsp_textures.html) [Source 10](https://cordutie.github.io/ddsp_textures/)

### What it is good for

Prototype continuous environmental sound for an installation from original rain or river recordings. [Source 1](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source 2](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/experiments/resynthesis.py) [Source 3](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/signal_processors/synthesizers.py) [Source 4](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/requirements.txt) [Source 5](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/main.py) [Source 6](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/architectures/DDSP.py) [Source 7](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/examples/config_template_subenv.json) [Source 8](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/training/wrapper.py) [Source 9](https://cordutie.github.io/projects/ddsp_textures.html) [Source 10](https://cordutie.github.io/ddsp_textures/)

### Demo & examples

Suggested exercise, untested. Try a bed of distant rain and a recording with isolated heavy drops. Note whether the latter begins to sound continuous. [Source 1](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source 2](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/experiments/resynthesis.py) [Source 3](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/signal_processors/synthesizers.py) [Source 4](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/requirements.txt) [Source 5](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/main.py) [Source 6](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/architectures/DDSP.py) [Source 7](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/examples/config_template_subenv.json) [Source 8](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/training/wrapper.py) [Source 9](https://cordutie.github.io/projects/ddsp_textures.html) [Source 10](https://cordutie.github.io/ddsp_textures/)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source 2](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/experiments/resynthesis.py) [Source 3](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/signal_processors/synthesizers.py) [Source 4](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/requirements.txt) [Source 5](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/main.py) [Source 6](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/architectures/DDSP.py) [Source 7](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/examples/config_template_subenv.json) [Source 8](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/training/wrapper.py) [Source 9](https://cordutie.github.io/projects/ddsp_textures.html) [Source 10](https://cordutie.github.io/ddsp_textures/)

1. Use an isolated Python environment and inspect requirements.txt, which pins torch and torchaudio to 2.5.1. Make the ddsp_textures package importable.
2. Copy examples/config_template_subenv.json and set audio_path to a directory of cleared recordings. Check the example’s 44.1 kHz setting against the material.
### First project

Use a copy of cleared material. [Source 1](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source 2](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/experiments/resynthesis.py) [Source 3](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/signal_processors/synthesizers.py) [Source 4](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/main.py) [Source 5](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/architectures/DDSP.py) [Source 6](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/examples/config_template_subenv.json) [Source 7](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/training/wrapper.py) [Source 8](https://cordutie.github.io/projects/ddsp_textures.html) [Source 9](https://cordutie.github.io/ddsp_textures/)

1. Use the documented python main.py train configuration.json route with the edited configuration. Check the output directory before a longer training session.
2. Compare the spacing of droplets in an original recording and a resynthesis. Preserve the configuration with each listening note.
### Hardware & software

Setup requirements [Source 1](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source 2](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/experiments/resynthesis.py) [Source 3](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/signal_processors/synthesizers.py) [Source 4](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/requirements.txt) [Source 5](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/main.py) [Source 6](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/architectures/DDSP.py) [Source 7](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/examples/config_template_subenv.json) [Source 8](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/training/wrapper.py) [Source 9](https://cordutie.github.io/projects/ddsp_textures.html) [Source 10](https://cordutie.github.io/ddsp_textures/)

- **Hardware:** RAM, GPU memory and working disk minima are undocumented. Long training costs remain uncertain.
- **Software:** Python, PyTorch, torchaudio, NumPy and librosa. The trainer selects CUDA if available and otherwise selects CPU.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/cordutie/ddsp_textures/blob/main/LICENSE) [Source 2](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source 3](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/experiments/resynthesis.py) [Source 4](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/signal_processors/synthesizers.py) [Source 5](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/requirements.txt) [Source 6](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/main.py) [Source 7](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/architectures/DDSP.py) [Source 8](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/examples/config_template_subenv.json) [Source 9](https://cordutie.github.io/projects/ddsp_textures.html) [Source 10](https://cordutie.github.io/ddsp_textures/) [Source 11](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/training/wrapper.py)

- **Code:** MIT
- **Weights:** The MIT code grant does not establish rights to the supplied recordings or learned checkpoints. Budget for local compute and use your own source material.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Total cost is unknown. Budget for hardware, hosting and rights.

### Why it merits attention

The README points to an absent P-VAE configuration. The available example and current main.py entry point target TexEnv. The authors report mixed resynthesis results. [Source 1](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source 2](https://github.com/cordutie/ddsp_textures/commit/8471e1ba16ba5796e3080004627d45da4c323566)

### Limitations

The README points to an absent P-VAE configuration. The available example and current main.py entry point target TexEnv. The authors report mixed resynthesis results. [Source 1](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md) [Source 2](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/experiments/resynthesis.py) [Source 3](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/signal_processors/synthesizers.py) [Source 4](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/requirements.txt) [Source 5](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/main.py) [Source 6](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/architectures/DDSP.py) [Source 7](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/examples/config_template_subenv.json) [Source 8](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/training/wrapper.py) [Source 9](https://cordutie.github.io/projects/ddsp_textures.html) [Source 10](https://cordutie.github.io/ddsp_textures/)

### Get the tool

- [Repository](https://github.com/cordutie/ddsp_textures)
- [Documentation](https://github.com/cordutie/ddsp_textures/blob/8471e1ba16ba5796e3080004627d45da4c323566/README.md)

## TexStat

Neural sound texture synthesis · Audio, music & voice · Computational art & creative coding

First detailed guide in this library.

### Quality assessment: Quality unverified

The authors warn that FAD may be unstable with the full feature set. A low distance alone cannot establish that an ambience works under dialogue.

Scope: Check whether a neural ambience generator preserves the changing density of an original field recording.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/cordutie/texstat/blob/main/LICENSE) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/torch_filterbanks/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/cordutie/texstat/blob/main/README.md)
- **Reproducible setup · documented:** PyTorch, torchaudio, NumPy and librosa. The evaluation examples expose CPU and CUDA options. Reproduction unconfirmed. [Source](https://github.com/cordutie/texstat/blob/main/README.md) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/requirements.txt)
- **Maintenance and support · documented:** Revision dated 2026-03-06. Ongoing support is unconfirmed. [Source](https://github.com/cordutie/texstat/commit/79819a3c86dacec670289aee887f13fd0057228e)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Both the main license and the embedded torch_filterbanks license use MIT terms. Retain both notices. Training data, models and compute costs are separate. [Source](https://github.com/cordutie/texstat/blob/main/README.md) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/segmentation.py) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/torch_filterbanks/LICENSE) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/fad.py) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/requirements.txt) [Source](https://cordutie.github.io/projects/ddsp_textures.html) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/functions.py) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/kad.py)

The authors warn that FAD may be unstable with the full feature set. A low distance alone cannot establish that an ambience works under dialogue. Source review only. We did not install or run it.

### How it uses AI

TexStat provides a differentiable loss for training generative audio models. It compares features of sound textures and can also evaluate batches of model output. [Source](https://github.com/cordutie/texstat/blob/main/README.md) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/segmentation.py) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/fad.py) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/requirements.txt) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/functions.py) [Source](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/kad.py) [Source](https://cordutie.github.io/projects/ddsp_textures.html)

### Introduction

TexStat provides a differentiable loss for training generative audio models. It compares features of sound textures and can also evaluate batches of model output. [Source 1](https://github.com/cordutie/texstat/blob/main/README.md) [Source 2](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/segmentation.py) [Source 3](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/fad.py) [Source 4](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/requirements.txt) [Source 5](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/functions.py) [Source 6](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/kad.py) [Source 7](https://cordutie.github.io/projects/ddsp_textures.html)

### What it is good for

Check whether a neural ambience generator preserves the changing density of an original field recording. [Source 1](https://github.com/cordutie/texstat/blob/main/README.md) [Source 2](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/segmentation.py) [Source 3](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/fad.py) [Source 4](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/requirements.txt) [Source 5](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/functions.py) [Source 6](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/kad.py) [Source 7](https://cordutie.github.io/projects/ddsp_textures.html)

### Demo & examples

Suggested exercise, untested. Compare two takes of a fountain with a synthetic version. Listen for lost splash transients even if the feature distance is low. [Source 1](https://github.com/cordutie/texstat/blob/main/README.md) [Source 2](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/segmentation.py) [Source 3](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/fad.py) [Source 4](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/requirements.txt) [Source 5](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/functions.py) [Source 6](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/kad.py) [Source 7](https://cordutie.github.io/projects/ddsp_textures.html)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/cordutie/texstat/blob/main/README.md) [Source 2](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/segmentation.py) [Source 3](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/fad.py) [Source 4](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/requirements.txt) [Source 5](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/functions.py) [Source 6](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/kad.py) [Source 7](https://cordutie.github.io/projects/ddsp_textures.html)

1. Install the pinned requirements in a Python environment. Match torch and torchaudio 2.5.1 to the compute device.
2. Open the documented training-loss example and check the real and generated input formats before adapting it to your model.
### First project

Use a copy of cleared material. [Source 1](https://github.com/cordutie/texstat/blob/main/README.md) [Source 2](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/segmentation.py) [Source 3](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/fad.py) [Source 4](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/functions.py) [Source 5](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/kad.py) [Source 6](https://cordutie.github.io/projects/ddsp_textures.html)

1. Compute the same subband statistics on two batches of authorized audio. Compare the feature vectors with the example L1 loss.
2. For a distribution comparison use the KAD example and repeat with several excerpts. Keep separate listening notes for rare isolated events.
### Hardware & software

Setup requirements [Source 1](https://github.com/cordutie/texstat/blob/main/README.md) [Source 2](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/segmentation.py) [Source 3](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/fad.py) [Source 4](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/requirements.txt) [Source 5](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/functions.py) [Source 6](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/kad.py) [Source 7](https://cordutie.github.io/projects/ddsp_textures.html)

- **Hardware:** There is no documented minimum RAM, VRAM or disk allocation for a batch. The full feature vectors can be large.
- **Software:** PyTorch, torchaudio, NumPy and librosa. The evaluation examples expose CPU and CUDA options.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/cordutie/texstat/blob/main/LICENSE) [Source 2](https://github.com/cordutie/texstat/blob/main/README.md) [Source 3](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/segmentation.py) [Source 4](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/torch_filterbanks/LICENSE) [Source 5](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/fad.py) [Source 6](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/requirements.txt) [Source 7](https://cordutie.github.io/projects/ddsp_textures.html) [Source 8](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/functions.py) [Source 9](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/kad.py)

- **Code:** MIT
- **Weights:** Both the main license and the embedded torch_filterbanks license use MIT terms. Retain both notices. Training data, models and compute costs are separate.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

The authors warn that FAD may be unstable with the full feature set. A low distance alone cannot establish that an ambience works under dialogue. [Source 1](https://github.com/cordutie/texstat/blob/main/README.md) [Source 2](https://github.com/cordutie/texstat/commit/79819a3c86dacec670289aee887f13fd0057228e)

### Limitations

The authors warn that FAD may be unstable with the full feature set. A low distance alone cannot establish that an ambience works under dialogue. [Source 1](https://github.com/cordutie/texstat/blob/main/README.md) [Source 2](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/segmentation.py) [Source 3](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/fad.py) [Source 4](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/requirements.txt) [Source 5](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/functions.py) [Source 6](https://github.com/cordutie/texstat/blob/79819a3c86dacec670289aee887f13fd0057228e/texstat/kad.py) [Source 7](https://cordutie.github.io/projects/ddsp_textures.html)

### Get the tool

- [Repository](https://github.com/cordutie/texstat)
- [Documentation](https://github.com/cordutie/texstat/blob/main/README.md)

## Traceframe

Creative learning & authoring · Editing, captions & post-production · Browser tools & web media

v0.15.0 to v0.16.0. A zoom can follow spoken explanation without a click.

### Quality assessment: Quality unverified

A focus animation can obscure a comparison or draw attention to private information. Use artificial data and inspect each zoom before sharing.

Scope: Show how two controls change a design while keeping their results visible together.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/milkstrawai/traceframe/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0)
- **Reproducible setup · documented:** Node.js, FFmpeg with ffprobe and libx264, Playwright Chromium and Phonon for narration. Reproduction unconfirmed. [Source](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/package.json)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source](https://github.com/milkstrawai/traceframe/commit/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Phonon’s package lists MIT or Apache 2.0. Check voice data rights separately. Download and compute costs remain local unless you choose a paid planning assistant. [Source](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/voice.mjs) [Source](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/package.json) [Source](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/render.mjs) [Source](https://registry.npmjs.org/phonon-tts/0.7.1)

A focus animation can obscure a comparison or draw attention to private information. Use artificial data and inspect each zoom before sharing. Source review only. We did not install or run it.

### How it uses AI

An AI assistant can plan a walkthrough and Phonon synthesizes its narration locally. The new narration focus can zoom into a detail without needing a click. [Source](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/voice.mjs) [Source](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/package.json) [Source](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/render.mjs) [Source](https://registry.npmjs.org/phonon-tts/0.7.1)

### Introduction

An AI assistant can plan a walkthrough and Phonon synthesizes its narration locally. The new narration focus can zoom into a detail without needing a click. [Source 1](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source 2](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source 3](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/voice.mjs) [Source 4](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/package.json) [Source 5](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/render.mjs) [Source 6](https://registry.npmjs.org/phonon-tts/0.7.1)

### What it is good for

Show how two controls change a design while keeping their results visible together. [Source 1](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source 2](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source 3](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/voice.mjs) [Source 4](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/package.json) [Source 5](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/render.mjs) [Source 6](https://registry.npmjs.org/phonon-tts/0.7.1)

### Demo & examples

Suggested exercise, untested. Narrate a comparison with no pointer movement. Check whether the active value is readable without losing its neighbor. [Source 1](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source 2](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source 3](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/voice.mjs) [Source 4](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/package.json) [Source 5](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/render.mjs) [Source 6](https://registry.npmjs.org/phonon-tts/0.7.1)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source 2](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source 3](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/voice.mjs) [Source 4](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/package.json) [Source 5](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/render.mjs) [Source 6](https://registry.npmjs.org/phonon-tts/0.7.1)

1. Prepare Node.js 22 or later and FFmpeg 5 or later with the codecs and filters listed by the publisher.
2. Install the documented Playwright Chromium shell. Select the narrated recording route with phonon-tts 0.7.1.
### First project

Use a copy of cleared material. [Source 1](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source 2](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source 3](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/voice.mjs) [Source 4](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/render.mjs) [Source 5](https://registry.npmjs.org/phonon-tts/0.7.1)

1. Set up a local example with synthetic content. Write a short flow using say and attach the focus change to the word that names a result.
2. Record one MP4 and inspect the moment the animation settles. If another step is needed, add a chapter with scenes.
### Hardware & software

Setup requirements [Source 1](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source 2](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source 3](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/voice.mjs) [Source 4](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/package.json) [Source 5](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/render.mjs) [Source 6](https://registry.npmjs.org/phonon-tts/0.7.1)

- **Hardware:** The examples use a 1280 by 800 viewport. Minimum RAM, graphics memory and free disk are unconfirmed.
- **Software:** Node.js, FFmpeg with ffprobe and libx264, Playwright Chromium and Phonon for narration.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/milkstrawai/traceframe/blob/main/LICENSE) [Source 2](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source 3](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source 4](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/voice.mjs) [Source 5](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/package.json) [Source 6](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/render.mjs) [Source 7](https://registry.npmjs.org/phonon-tts/0.7.1)

- **Code:** MIT
- **Weights:** Phonon’s package lists MIT or Apache 2.0. Check voice data rights separately. Download and compute costs remain local unless you choose a paid planning assistant.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A focus animation can obscure a comparison or draw attention to private information. Use artificial data and inspect each zoom before sharing. [Source 1](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source 2](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source 3](https://github.com/milkstrawai/traceframe/commit/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7)

### Limitations

A focus animation can obscure a comparison or draw attention to private information. Use artificial data and inspect each zoom before sharing. [Source 1](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md) [Source 2](https://github.com/milkstrawai/traceframe/releases/tag/v0.16.0) [Source 3](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/voice.mjs) [Source 4](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/package.json) [Source 5](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/src/render.mjs) [Source 6](https://registry.npmjs.org/phonon-tts/0.7.1)

### Get the tool

- [Repository](https://github.com/milkstrawai/traceframe)
- [Documentation](https://github.com/milkstrawai/traceframe/blob/52c1487a23f04761a1bdab7fa17c3c9f8bcaa8c7/README.md)

## ComfyUI AusBoss

Video, animation & film · Images & design · Editing, captions & post-production

v2.34.0 to v2.37.0. The video saver keeps all results from a list, avoiding overwrites between clips.

### Quality assessment: Quality unverified

A user reported a freeze on a 32 GB Windows machine in the Color Match node with a 749-frame batch. The discussion has closed. The affected node differs from the list saver.

Scope: Deliver several restoration variations for side-by-side review.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0)
- **Reproducible setup · documented:** ComfyUI, its compatible Python environment and a supported upscaling checkpoint. Reproduction unconfirmed. [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/pyproject.toml) [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/docs/AUSBOSS_NODES_SaveVideo.md)
- **Maintenance and support · documented:** Revision dated 2026-12-26. A user reported a freeze on a 32 GB Windows machine in the Color Match node with a 749-frame batch. The discussion has closed. The affected node differs from the list saver. [Source](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source](https://github.com/ausboss/ComfyUI-AusBoss/commit/fd02f8c063888e38b00cd0de539f53c15cbf12ec) [Source](https://github.com/ausboss/ComfyUI-AusBoss/issues/494)
- **Independent use · unknown:** A user reported a freeze on a 32 GB Windows machine in the Color Match node with a 749-frame batch. The discussion has closed. The affected node differs from the list saver. The evidence does not confirm independent use of the complete workflow. [Source](https://github.com/ausboss/ComfyUI-AusBoss/issues/494)
- **Models, services and costs · documented:** The node license covers code. Check the chosen upscaler weights, host and codec terms separately. Account for rendering time and storage. [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_upscale.py) [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/shared/video_ui.mjs) [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/pyproject.toml) [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/docs/AUSBOSS_NODES_SaveVideo.md) [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_save_video.py)

Keeping every output can require substantially more storage. Verify completion for every input before clearing temporary renders. Source review only. We did not install or run it.

### How it uses AI

The node pack supports neural upscaling with SeedVR2 or Kandinsky SR. The revised Save Video node keeps the individual outputs of a list instead of overwriting earlier clips. [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_upscale.py) [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/shared/video_ui.mjs) [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/pyproject.toml) [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/docs/AUSBOSS_NODES_SaveVideo.md) [Source](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_save_video.py)

### Introduction

The node pack supports neural upscaling with SeedVR2 or Kandinsky SR. The revised Save Video node keeps the individual outputs of a list instead of overwriting earlier clips. [Source 1](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source 2](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source 3](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_upscale.py) [Source 4](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/shared/video_ui.mjs) [Source 5](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/pyproject.toml) [Source 6](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/docs/AUSBOSS_NODES_SaveVideo.md) [Source 7](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_save_video.py)

### What it is good for

Deliver several restoration variations for side-by-side review. [Source 1](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source 2](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source 3](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_upscale.py) [Source 4](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/shared/video_ui.mjs) [Source 5](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/pyproject.toml) [Source 6](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/docs/AUSBOSS_NODES_SaveVideo.md) [Source 7](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_save_video.py)

### Demo & examples

Suggested exercise, untested. Place a different frame counter in each short test clip and verify both survive one queued run. [Source 1](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source 2](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source 3](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_upscale.py) [Source 4](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/shared/video_ui.mjs) [Source 5](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/pyproject.toml) [Source 6](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/docs/AUSBOSS_NODES_SaveVideo.md) [Source 7](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_save_video.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source 2](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source 3](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_upscale.py) [Source 4](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/shared/video_ui.mjs) [Source 5](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/pyproject.toml) [Source 6](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/docs/AUSBOSS_NODES_SaveVideo.md) [Source 7](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_save_video.py)

1. Use ComfyUI 0.27.1 or later. Find AusBoss in the Custom Nodes Manager and review its dependencies.
2. Install the pack through the manager, restart the host and locate its nodes. Check the required upscale model separately.
### First project

Use a copy of cleared material. [Source 1](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source 2](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source 3](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_upscale.py) [Source 4](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/shared/video_ui.mjs) [Source 5](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/docs/AUSBOSS_NODES_SaveVideo.md) [Source 6](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_save_video.py)

1. Feed a short cleared clip through an upscale node. Include two distinct input clips when testing list output.
2. Use Save Video and inspect each saved clip for a unique name, duration and intact last frame.
### Hardware & software

Setup requirements [Source 1](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source 2](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source 3](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_upscale.py) [Source 4](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/shared/video_ui.mjs) [Source 5](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/pyproject.toml) [Source 6](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/docs/AUSBOSS_NODES_SaveVideo.md) [Source 7](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_save_video.py)

- **Hardware:** The hardware and storage budget depends on the model and frame dimensions. No universal RAM or VRAM minimum was verified.
- **Software:** ComfyUI, its compatible Python environment and a supported upscaling checkpoint.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/ausboss/ComfyUI-AusBoss/blob/main/LICENSE) [Source 2](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source 3](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source 4](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_upscale.py) [Source 5](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/shared/video_ui.mjs) [Source 6](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/pyproject.toml) [Source 7](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/docs/AUSBOSS_NODES_SaveVideo.md) [Source 8](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_save_video.py)

- **Code:** MIT
- **Weights:** The node license covers code. Check the chosen upscaler weights, host and codec terms separately. Account for rendering time and storage.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A user reported a freeze on a 32 GB Windows machine in the Color Match node with a 749-frame batch. The discussion has closed. The affected node differs from the list saver. [Source 1](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source 2](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source 3](https://github.com/ausboss/ComfyUI-AusBoss/commit/fd02f8c063888e38b00cd0de539f53c15cbf12ec) [Source 4](https://github.com/ausboss/ComfyUI-AusBoss/issues/494)

### Limitations

Keeping every output can require substantially more storage. Verify completion for every input before clearing temporary renders. A user reported a freeze on a 32 GB Windows machine in the Color Match node with a 749-frame batch. The discussion has closed. The affected node differs from the list saver. [Source 1](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md) [Source 2](https://github.com/ausboss/ComfyUI-AusBoss/releases/tag/v2.37.0) [Source 3](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_upscale.py) [Source 4](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/shared/video_ui.mjs) [Source 5](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/pyproject.toml) [Source 6](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/js/docs/AUSBOSS_NODES_SaveVideo.md) [Source 7](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/nodes/node_save_video.py) [Source 8](https://github.com/ausboss/ComfyUI-AusBoss/issues/494)

### Get the tool

- [Repository](https://github.com/ausboss/ComfyUI-AusBoss)
- [Documentation](https://github.com/ausboss/ComfyUI-AusBoss/blob/fd02f8c063888e38b00cd0de539f53c15cbf12ec/README.md)

## SFX Tagger

Timing sound effects to picture · Audio, music & voice · Video, animation & film

v0.6.0 to v0.7.1. Sound selection now distinguishes deliberate reuse within a group from reuse between groups.

### Quality assessment: Quality unverified

Automatic selection can miss subtle motion and speech. Review the group boundaries before treating deliberate repeats as errors.

Scope: Design button sounds that stay recognizable within a scene without repeating one recording throughout a video.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/yuvacreator/sfx-tagger/blob/main/LICENSE) [Source](https://huggingface.co/laion/clap-htsat-unfused)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1)
- **Reproducible setup · documented:** Python, FFmpeg and the optional CLAP dependencies. The separate Apple Vision route needs macOS and Swift. Reproduction unconfirmed. [Source](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/pyproject.toml)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source](https://github.com/yuvacreator/sfx-tagger/commit/f395843a1a819a5e0c7851fd0255c58fcec71447)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The laion/clap-htsat-unfused model card lists Apache 2.0. Verify each sound’s license independently. Local analysis and storage have costs. [Source](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/pyproject.toml) [Source](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/ai_tagger.py) [Source](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/providers.py) [Source](https://huggingface.co/laion/clap-htsat-unfused)

Automatic selection can miss subtle motion and speech. Review the group boundaries before treating deliberate repeats as errors. Source review only. We did not install or run it.

### How it uses AI

Optional local CLAP embeddings describe a sound without relying on its filename. The revised planner can reuse a consistent effect within one group of interface gestures and vary it for the next group. [Source](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/pyproject.toml) [Source](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/ai_tagger.py) [Source](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/providers.py) [Source](https://huggingface.co/laion/clap-htsat-unfused)

### Introduction

Optional local CLAP embeddings describe a sound without relying on its filename. The revised planner can reuse a consistent effect within one group of interface gestures and vary it for the next group. [Source 1](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source 2](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source 3](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/pyproject.toml) [Source 4](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/ai_tagger.py) [Source 5](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/providers.py) [Source 6](https://huggingface.co/laion/clap-htsat-unfused)

### What it is good for

Design button sounds that stay recognizable within a scene without repeating one recording throughout a video. [Source 1](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source 2](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source 3](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/pyproject.toml) [Source 4](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/ai_tagger.py) [Source 5](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/providers.py) [Source 6](https://huggingface.co/laion/clap-htsat-unfused)

### Demo & examples

Suggested exercise, untested. Compare a group of three taps with a second set of taps in another panel. Listen for continuity within each group. [Source 1](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source 2](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source 3](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/pyproject.toml) [Source 4](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/ai_tagger.py) [Source 5](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/providers.py) [Source 6](https://huggingface.co/laion/clap-htsat-unfused)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source 2](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source 3](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/pyproject.toml) [Source 4](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/ai_tagger.py) [Source 5](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/providers.py) [Source 6](https://huggingface.co/laion/clap-htsat-unfused)

1. Prepare Python 3.10 or later and FFmpeg. Use the documented editable installation with the ai extra to include CLAP.
2. Check the setup with the publisher’s doctor command. Scan a folder of cleared effects into a local index.
### First project

Use a copy of cleared material. [Source 1](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source 2](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source 3](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/ai_tagger.py) [Source 4](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/providers.py) [Source 5](https://huggingface.co/laion/clap-htsat-unfused)

1. Prepare a short interface capture with two groups of taps. Plan effects with the index and review the proposed takes.
2. Compare the two groups, inspect the cue timing and audition the exported stems against picture.
### Hardware & software

Setup requirements [Source 1](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source 2](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source 3](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/pyproject.toml) [Source 4](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/ai_tagger.py) [Source 5](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/providers.py) [Source 6](https://huggingface.co/laion/clap-htsat-unfused)

- **Hardware:** The project also supplies a procedural CPU route. The CLAP model’s RAM, VRAM and disk minima remain unconfirmed.
- **Software:** Python, FFmpeg and the optional CLAP dependencies. The separate Apple Vision route needs macOS and Swift.
- **Platforms:** See the documented scope for macOS.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/yuvacreator/sfx-tagger/blob/main/LICENSE) [Source 2](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source 3](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source 4](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/pyproject.toml) [Source 5](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/ai_tagger.py) [Source 6](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/providers.py) [Source 7](https://huggingface.co/laion/clap-htsat-unfused)

- **Code:** MIT
- **Weights:** The laion/clap-htsat-unfused model card lists Apache 2.0. Verify each sound’s license independently. Local analysis and storage have costs.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Total cost is unknown. Budget for hardware, hosting and rights.

### Why it merits attention

Automatic selection can miss subtle motion and speech. Review the group boundaries before treating deliberate repeats as errors. [Source 1](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source 2](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source 3](https://github.com/yuvacreator/sfx-tagger/commit/f395843a1a819a5e0c7851fd0255c58fcec71447)

### Limitations

Automatic selection can miss subtle motion and speech. Review the group boundaries before treating deliberate repeats as errors. [Source 1](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md) [Source 2](https://github.com/yuvacreator/sfx-tagger/releases/tag/v0.7.1) [Source 3](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/pyproject.toml) [Source 4](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/ai_tagger.py) [Source 5](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/src/sfx_tagger/providers.py) [Source 6](https://huggingface.co/laion/clap-htsat-unfused)

### Get the tool

- [Repository](https://github.com/yuvacreator/sfx-tagger)
- [Documentation](https://github.com/yuvacreator/sfx-tagger/blob/f395843a1a819a5e0c7851fd0255c58fcec71447/README.md)

## OctopusBridge

Games & production pipelines · Images & design

7.36 to v8.1.0. The new in-app text reader handles writing on pictures as well as the on-screen overlay. Language data is downloaded separately.

### Quality assessment: Quality unverified

The 8.1.0 release says the new recognition path has yet to be checked on real games. Thai, Hindi and Bulgarian are specifically unconfirmed. Keep original artwork.

Scope: Localize illustrated signs in a game project you have permission to modify.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Reviewed the entire GPL-3.0 software license, including source and redistribution requirements, warranty and liability language and application appendix. Only formatting and links differ from the reference. [Source](https://github.com/DezFix/OctopusBridge/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0)
- **Reproducible setup · documented:** Windows 10 or 11. WebView2 and Rust are relevant to the source build. The model route requires a compatible service. Reproduction unconfirmed. [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/docs/GUIDE.md)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source](https://github.com/DezFix/OctopusBridge/commit/f2f76591329945381704ab3473e16124a7602b04)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The publisher identifies Apache-2.0 for the separate PP-OCRv5 networks. Offline recognition after download does not establish offline translation. Check translation provider fees and data handling. [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/video.rs) [Source](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/detect.rs) [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/docs/GUIDE.md) [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/core/src/ocr.rs) [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/app/src/ocr.rs) [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/ui/pictures.js)

The 8.1.0 release says the new recognition path has yet to be checked on real games. Thai, Hindi and Bulgarian are specifically unconfirmed. Keep original artwork. Source review only. We did not install or run it.

### How it uses AI

PP-OCRv5 reads lettering in a game image locally. The picture translation workflow replaces the text and presents the result for approval. [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/video.rs) [Source](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/detect.rs) [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/docs/GUIDE.md) [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/core/src/ocr.rs) [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/app/src/ocr.rs) [Source](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/ui/pictures.js)

### Introduction

PP-OCRv5 reads lettering in a game image locally. The picture translation workflow replaces the text and presents the result for approval. [Source 1](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source 2](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source 3](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/video.rs) [Source 4](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/detect.rs) [Source 5](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/docs/GUIDE.md) [Source 6](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/core/src/ocr.rs) [Source 7](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/app/src/ocr.rs) [Source 8](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/ui/pictures.js)

### What it is good for

Localize illustrated signs in a game project you have permission to modify. [Source 1](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source 2](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source 3](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/video.rs) [Source 4](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/detect.rs) [Source 5](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/docs/GUIDE.md) [Source 6](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/core/src/ocr.rs) [Source 7](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/app/src/ocr.rs) [Source 8](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/ui/pictures.js)

### Demo & examples

Suggested exercise, untested. Try a sign with outlined lettering against a textured wall and check the painted edges and line breaks after translation. [Source 1](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source 2](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source 3](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/video.rs) [Source 4](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/detect.rs) [Source 5](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/docs/GUIDE.md) [Source 6](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/core/src/ocr.rs) [Source 7](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/app/src/ocr.rs) [Source 8](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/ui/pictures.js)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source 2](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source 3](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/video.rs) [Source 4](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/detect.rs) [Source 5](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/docs/GUIDE.md) [Source 6](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/core/src/ocr.rs) [Source 7](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/app/src/ocr.rs) [Source 8](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/ui/pictures.js)

1. Use the Windows 10 or 11 release after verifying its provenance. The publisher says the binary is unsigned. The source route uses Rust and WebView2.
2. Back up the game and saves, open a separate test copy and select a translation service for material you can share.
### First project

Use a copy of cleared material. [Source 1](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source 2](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source 3](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/video.rs) [Source 4](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/detect.rs) [Source 5](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/docs/GUIDE.md) [Source 6](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/core/src/ocr.rs) [Source 7](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/app/src/ocr.rs) [Source 8](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/ui/pictures.js)

1. Open Tools and then Picture translation in the Translation tab. Choose the source language and download the recognition data once.
2. Compare each proposed replacement with the original picture. Check paint texture and letter spacing before confirming an image.
### Hardware & software

Setup requirements [Source 1](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source 2](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source 3](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/video.rs) [Source 4](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/detect.rs) [Source 5](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/docs/GUIDE.md) [Source 6](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/core/src/ocr.rs) [Source 7](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/app/src/ocr.rs) [Source 8](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/ui/pictures.js)

- **Hardware:** The release describes language downloads of 13 to 22 MB. Minimum RAM, VRAM and total storage are undocumented.
- **Software:** Windows 10 or 11. WebView2 and Rust are relevant to the source build. The model route requires a compatible service.
- **Platforms:** See the documented scope for Windows.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/DezFix/OctopusBridge/blob/main/LICENSE) [Source 2](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source 3](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source 4](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/video.rs) [Source 5](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/detect.rs) [Source 6](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/docs/GUIDE.md) [Source 7](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/core/src/ocr.rs) [Source 8](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/app/src/ocr.rs) [Source 9](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/ui/pictures.js)

- **Code:** GPL-3.0
- **Weights:** The publisher identifies Apache-2.0 for the separate PP-OCRv5 networks. Offline recognition after download does not establish offline translation. Check translation provider fees and data handling.
- **Commercial:** Check copyleft and corresponding source obligations when distributing the software or modified builds. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

The 8.1.0 release says the new recognition path has yet to be checked on real games. Thai, Hindi and Bulgarian are specifically unconfirmed. Keep original artwork. [Source 1](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source 2](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source 3](https://github.com/DezFix/OctopusBridge/commit/f2f76591329945381704ab3473e16124a7602b04)

### Limitations

The 8.1.0 release says the new recognition path has yet to be checked on real games. Thai, Hindi and Bulgarian are specifically unconfirmed. Keep original artwork. [Source 1](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md) [Source 2](https://github.com/DezFix/OctopusBridge/releases/tag/v8.1.0) [Source 3](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/video.rs) [Source 4](https://github.com/DezFix/OctopusBridge/blob/1a89e67a035156e720fa4c4d0234e10611539e3b/core/src/detect.rs) [Source 5](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/docs/GUIDE.md) [Source 6](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/core/src/ocr.rs) [Source 7](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/app/src/ocr.rs) [Source 8](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/ui/pictures.js)

### Get the tool

- [Repository](https://github.com/DezFix/OctopusBridge)
- [Documentation](https://github.com/DezFix/OctopusBridge/blob/f2f76591329945381704ab3473e16124a7602b04/README.md)

## Chalkpress

Creative learning & authoring · Creative publishing & presentation · Accessible media & assistive creation

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

One drawing can evolve between selected frames. Keep the original lecture available and check the alignment at slide changes.

Scope: Prepare a searchable illustrated companion to a workshop recording.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read the entire Apache License 2.0, including the copyright and patent grants, license and notice retention, modifications, warranty disclaimer, liability limits and the project-specific copyright notice. [Source](https://github.com/luolin1024/chalkpress-skill/blob/main/LICENSE) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/terms.py)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md)
- **Reproducible setup · documented:** Python, local Whisper and the selected language extras. A compatible assistant is separate. Reproduction unconfirmed. [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/pyproject.toml)
- **Maintenance and support · documented:** Revision dated 2026-11-11. Ongoing support is unconfirmed. [Source](https://github.com/luolin1024/chalkpress-skill/releases/tag/v0.1.0) [Source](https://github.com/luolin1024/chalkpress-skill/commit/d12cd14f9f52861fd44e8b35ecdd0f370a99f924)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Whisper model terms and any assistant cost are separate. Keep participant information out of remote prompts. [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/asr.py) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/pyproject.toml) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/cli.py) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/pdf.py) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/align.py) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/terms.py)

One drawing can evolve between selected frames. Keep the original lecture available and check the alignment at slide changes. Source review only. We did not install or run it.

### How it uses AI

Local Whisper recognition supplies timed speech for a handout. The pipeline matches text with lecture frames and can pass synthesis to a chosen language-model assistant. [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/asr.py) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/pyproject.toml) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/cli.py) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/pdf.py) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/align.py) [Source](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/terms.py)

### Introduction

Local Whisper recognition supplies timed speech for a handout. The pipeline matches text with lecture frames and can pass synthesis to a chosen language-model assistant. [Source 1](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md) [Source 2](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/asr.py) [Source 3](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/pyproject.toml) [Source 4](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/cli.py) [Source 5](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/pdf.py) [Source 6](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/align.py) [Source 7](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/terms.py)

### What it is good for

Prepare a searchable illustrated companion to a workshop recording. [Source 1](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md) [Source 2](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/asr.py) [Source 3](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/pyproject.toml) [Source 4](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/cli.py) [Source 5](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/pdf.py) [Source 6](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/align.py) [Source 7](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/terms.py)

### Demo & examples

Suggested exercise, untested. Search the PDF for a specialist term and check whether the right diagram appears on the same page. [Source 1](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md) [Source 2](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/asr.py) [Source 3](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/pyproject.toml) [Source 4](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/cli.py) [Source 5](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/pdf.py) [Source 6](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/align.py) [Source 7](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/terms.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md) [Source 2](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/asr.py) [Source 3](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/pyproject.toml) [Source 4](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/cli.py) [Source 5](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/pdf.py) [Source 6](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/align.py) [Source 7](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/terms.py)

1. Review the Python project and choose the documented transcription extras. The Chinese example uses zh and asr, with mac in place of asr on Apple Silicon.
2. Prepare a cleared recording and technical vocabulary. Check the transcript language before extraction.
### First project

Use a copy of cleared material. [Source 1](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md) [Source 2](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/asr.py) [Source 3](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/cli.py) [Source 4](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/pdf.py) [Source 5](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/align.py) [Source 6](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/terms.py)

1. Transcribe a short lesson and correct names in the subtitle file.
2. Build the PDF and compare the words on each page with the corresponding diagram and time interval.
### Hardware & software

Setup requirements [Source 1](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md) [Source 2](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/asr.py) [Source 3](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/pyproject.toml) [Source 4](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/cli.py) [Source 5](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/pdf.py) [Source 6](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/align.py) [Source 7](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/terms.py)

- **Hardware:** The publisher describes an Apple Silicon option. Memory and disk requirements for a long course are unclear.
- **Software:** Python, local Whisper and the selected language extras. A compatible assistant is separate.
- **Platforms:** See the documented scope for macOS.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/luolin1024/chalkpress-skill/blob/main/LICENSE) [Source 2](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md) [Source 3](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/asr.py) [Source 4](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/pyproject.toml) [Source 5](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/cli.py) [Source 6](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/pdf.py) [Source 7](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/align.py) [Source 8](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/terms.py)

- **Code:** Apache-2.0
- **Weights:** Whisper model terms and any assistant cost are separate. Keep participant information out of remote prompts.
- **Commercial:** Review notice, change and patent terms before distribution. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

One drawing can evolve between selected frames. Keep the original lecture available and check the alignment at slide changes. [Source 1](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md) [Source 2](https://github.com/luolin1024/chalkpress-skill/releases/tag/v0.1.0) [Source 3](https://github.com/luolin1024/chalkpress-skill/commit/d12cd14f9f52861fd44e8b35ecdd0f370a99f924)

### Limitations

One drawing can evolve between selected frames. Keep the original lecture available and check the alignment at slide changes. [Source 1](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md) [Source 2](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/asr.py) [Source 3](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/pyproject.toml) [Source 4](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/cli.py) [Source 5](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/pdf.py) [Source 6](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/align.py) [Source 7](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/chalkpress/terms.py)

### Get the tool

- [Repository](https://github.com/luolin1024/chalkpress-skill)
- [Documentation](https://github.com/luolin1024/chalkpress-skill/blob/d12cd14f9f52861fd44e8b35ecdd0f370a99f924/README.md)

## Multimodal Video Editing Pipeline

Editing, captions & post-production · Video, animation & film

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

A transcript match need not show the named action. Validate edits in the host before committing a timeline.

Scope: Produce a rough assembly of relevant shots from multilingual footage.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md)
- **Reproducible setup · documented:** Python 3.8 or later, CUDA 11.8 or later for the documented GPU path. DaVinci Resolve is a separate host. Reproduction unconfirmed. [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md) [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step2_transcription.py) [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5b_xml_generator.py) [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5c_video_trimmer.py)
- **Maintenance and support · documented:** Revision dated 2026-01-15. Ongoing support is unconfirmed. [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/commit/c1e0f74d0d329c7577f58a8a29d95ec931419f74)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Whisper and Qwen terms apply separately. Check the NVIDIA API’s terms, costs and data handling before using hosted DeepSeek reasoning. [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md) [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step2_transcription.py) [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5b_xml_generator.py) [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5c_video_trimmer.py)

A transcript match need not show the named action. Validate edits in the host before committing a timeline. Source review only. We did not install or run it.

### How it uses AI

Whisper creates transcripts and Qwen2-VL describes frames. The workflow uses these signals to find shots and export an FCPXML timeline. [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md) [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step2_transcription.py) [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5b_xml_generator.py) [Source](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5c_video_trimmer.py)

### Introduction

Whisper creates transcripts and Qwen2-VL describes frames. The workflow uses these signals to find shots and export an FCPXML timeline. [Source 1](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md) [Source 2](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step2_transcription.py) [Source 3](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5b_xml_generator.py) [Source 4](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5c_video_trimmer.py)

### What it is good for

Produce a rough assembly of relevant shots from multilingual footage. [Source 1](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md) [Source 2](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step2_transcription.py) [Source 3](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5b_xml_generator.py) [Source 4](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5c_video_trimmer.py)

### Demo & examples

Suggested exercise, untested. Find a person pointing at a prop and compare that cut with the moment they name it. [Source 1](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md) [Source 2](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step2_transcription.py) [Source 3](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5b_xml_generator.py) [Source 4](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5c_video_trimmer.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md) [Source 2](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step2_transcription.py) [Source 3](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5b_xml_generator.py) [Source 4](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5c_video_trimmer.py)

1. Review INSTALLATION.md and prepare the Python requirements with compatible CUDA support.
2. Configure the selected Whisper and Qwen2-VL models and check whether your intended search uses the hosted DeepSeek route.
### First project

Use a copy of cleared material. [Source 1](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md) [Source 2](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step2_transcription.py) [Source 3](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5b_xml_generator.py) [Source 4](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5c_video_trimmer.py)

1. Point the main Python entry at a folder of short cleared takes. Compare a transcript search with a search based on a visible action.
2. Import the FCPXML 1.9 result into a test Resolve project. Check clip links and cut positions against the original media.
### Hardware & software

Setup requirements [Source 1](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md) [Source 2](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step2_transcription.py) [Source 3](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5b_xml_generator.py) [Source 4](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5c_video_trimmer.py)

- **Hardware:** The publisher lists a GTX 1060 with 6 GB VRAM, 8 GB RAM and 20 GB disk as a baseline. Check larger model combinations separately.
- **Software:** Python 3.8 or later, CUDA 11.8 or later for the documented GPU path. DaVinci Resolve is a separate host.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/main/LICENSE) [Source 2](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md) [Source 3](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step2_transcription.py) [Source 4](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5b_xml_generator.py) [Source 5](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5c_video_trimmer.py)

- **Code:** MIT
- **Weights:** Whisper and Qwen terms apply separately. Check the NVIDIA API’s terms, costs and data handling before using hosted DeepSeek reasoning.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A transcript match need not show the named action. Validate edits in the host before committing a timeline. [Source 1](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md) [Source 2](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/commit/c1e0f74d0d329c7577f58a8a29d95ec931419f74)

### Limitations

A transcript match need not show the named action. Validate edits in the host before committing a timeline. [Source 1](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md) [Source 2](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step2_transcription.py) [Source 3](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5b_xml_generator.py) [Source 4](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/src/pipeline/step5c_video_trimmer.py)

### Get the tool

- [Repository](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project)
- [Documentation](https://github.com/AHSharan/IIT-Ropar-End-SEM-Project/blob/c1e0f74d0d329c7577f58a8a29d95ec931419f74/README.md)

## AtmosPlayer

Audio, music & voice · Audio archive restoration and transcription

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

Fallback denoising can be mistaken for neural processing. Listen for softened consonants and retain the original.

Scope: Compare restoration passes on a copy of a noisy archival interview.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/bharadi/AtmosPlayer/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md)
- **Reproducible setup · documented:** Windows desktop, Rust and Cargo for source builds, ONNX Runtime with CPU or DirectML options. Reproduction unconfirmed. [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/scripts/setup_models.py) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/Cargo.toml)
- **Maintenance and support · documented:** Revision dated 2026-12-18. Ongoing support is unconfirmed. [Source](https://github.com/bharadi/AtmosPlayer/releases/tag/v1.0.1) [Source](https://github.com/bharadi/AtmosPlayer/commit/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Obtain the selected network under its own terms. Budget for model storage and compute. The code grant does not cover an archive’s recordings. [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/scripts/setup_models.py) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/Cargo.toml) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/mod.rs) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/smtc.rs) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/player.rs) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/wasapi_engine.rs)

Fallback denoising can be mistaken for neural processing. Listen for softened consonants and retain the original. Source review only. We did not install or run it.

### How it uses AI

The Windows restoration tool offers ONNX inference with BS-RoFormer or HTDemucs for stem cleaning and Apollo for restoration. Signal-processing fallbacks can also produce output. [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/scripts/setup_models.py) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/Cargo.toml) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/mod.rs) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/smtc.rs) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/player.rs) [Source](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/wasapi_engine.rs)

### Introduction

The Windows restoration tool offers ONNX inference with BS-RoFormer or HTDemucs for stem cleaning and Apollo for restoration. Signal-processing fallbacks can also produce output. [Source 1](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md) [Source 2](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/scripts/setup_models.py) [Source 3](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/Cargo.toml) [Source 4](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/mod.rs) [Source 5](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/smtc.rs) [Source 6](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/player.rs) [Source 7](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/wasapi_engine.rs)

### What it is good for

Compare restoration passes on a copy of a noisy archival interview. [Source 1](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md) [Source 2](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/scripts/setup_models.py) [Source 3](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/Cargo.toml) [Source 4](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/mod.rs) [Source 5](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/smtc.rs) [Source 6](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/player.rs) [Source 7](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/wasapi_engine.rs)

### Demo & examples

Suggested exercise, untested. Compare a breath and a background hiss before and after processing. [Source 1](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md) [Source 2](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/scripts/setup_models.py) [Source 3](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/Cargo.toml) [Source 4](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/mod.rs) [Source 5](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/smtc.rs) [Source 6](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/player.rs) [Source 7](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/wasapi_engine.rs)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md) [Source 2](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/scripts/setup_models.py) [Source 3](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/Cargo.toml) [Source 4](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/mod.rs) [Source 5](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/smtc.rs) [Source 6](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/player.rs) [Source 7](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/wasapi_engine.rs)

1. Prepare the native Windows Rust build and check the project’s ONNX model instructions.
2. Use the documented Cargo release build. Confirm that the intended network is available before exporting audio.
### First project

Use a copy of cleared material. [Source 1](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md) [Source 2](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/scripts/setup_models.py) [Source 3](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/mod.rs) [Source 4](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/smtc.rs) [Source 5](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/player.rs) [Source 6](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/wasapi_engine.rs)

1. Drop a working copy into the player and compare a noisy pause with the beginning of a word.
2. Export a WAV test and record whether model inference or a fallback ran. Listen against the untouched recording at matched loudness.
### Hardware & software

Setup requirements [Source 1](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md) [Source 2](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/scripts/setup_models.py) [Source 3](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/Cargo.toml) [Source 4](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/mod.rs) [Source 5](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/smtc.rs) [Source 6](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/player.rs) [Source 7](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/wasapi_engine.rs)

- **Hardware:** The publisher does not establish a universal RAM, disk or GPU memory minimum across networks.
- **Software:** Windows desktop, Rust and Cargo for source builds, ONNX Runtime with CPU or DirectML options.
- **Platforms:** See the documented scope for Windows.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/bharadi/AtmosPlayer/blob/main/LICENSE) [Source 2](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md) [Source 3](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/scripts/setup_models.py) [Source 4](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/Cargo.toml) [Source 5](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/mod.rs) [Source 6](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/smtc.rs) [Source 7](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/player.rs) [Source 8](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/wasapi_engine.rs)

- **Code:** MIT
- **Weights:** Obtain the selected network under its own terms. Budget for model storage and compute. The code grant does not cover an archive’s recordings.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

Fallback denoising can be mistaken for neural processing. Listen for softened consonants and retain the original. [Source 1](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md) [Source 2](https://github.com/bharadi/AtmosPlayer/releases/tag/v1.0.1) [Source 3](https://github.com/bharadi/AtmosPlayer/commit/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a)

### Limitations

Fallback denoising can be mistaken for neural processing. Listen for softened consonants and retain the original. [Source 1](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md) [Source 2](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/scripts/setup_models.py) [Source 3](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/Cargo.toml) [Source 4](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/mod.rs) [Source 5](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/smtc.rs) [Source 6](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/player.rs) [Source 7](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/src/audio/wasapi_engine.rs)

### Get the tool

- [Repository](https://github.com/bharadi/AtmosPlayer)
- [Documentation](https://github.com/bharadi/AtmosPlayer/blob/c4234ecd13e135abbb179ebb65ccb35a7cd96d0a/README.md)

## Cutout Story Engine

Motion capture & character animation · Storyboarding, narrative & comics · Vector graphics, illustration & textures

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

A generated episode can change visual proportions between shots. Reuse the same puppet and inspect matching poses across the cut.

Scope: Block out a short vertical scene with original characters and a temporary voice track.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Bilgehano/cutout-story-engine/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md)
- **Reproducible setup · documented:** Node.js, a compatible agent host, Remotion, Rhubarb Lip Sync and FFmpeg for the 2D path. Reproduction unconfirmed. [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/gemini.mjs) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/film-audio.mjs) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/init.mjs) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/studio.mjs) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/src/Root.tsx)
- **Maintenance and support · documented:** Revision dated 2026-12-25. Ongoing support is unconfirmed. [Source](https://github.com/Bilgehano/cutout-story-engine/commit/c5fedb38a366e2884920a3b7c64733a1c2c500ac)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Check the separate ElevenLabs usage allowance, assistant fees, Remotion terms and permission to use each voice. [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/gemini.mjs) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/film-audio.mjs) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/init.mjs) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/studio.mjs) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/src/Root.tsx)

A generated episode can change visual proportions between shots. Reuse the same puppet and inspect matching poses across the cut. Source review only. We did not install or run it.

### How it uses AI

A connected assistant converts a premise into staged SVG puppet scenes. ElevenLabs supplies the voice track and Remotion renders the 2D sequence. [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/gemini.mjs) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/film-audio.mjs) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/init.mjs) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/studio.mjs) [Source](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/src/Root.tsx)

### Introduction

A connected assistant converts a premise into staged SVG puppet scenes. ElevenLabs supplies the voice track and Remotion renders the 2D sequence. [Source 1](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md) [Source 2](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/gemini.mjs) [Source 3](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/film-audio.mjs) [Source 4](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/init.mjs) [Source 5](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/studio.mjs) [Source 6](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/src/Root.tsx)

### What it is good for

Block out a short vertical scene with original characters and a temporary voice track. [Source 1](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md) [Source 2](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/gemini.mjs) [Source 3](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/film-audio.mjs) [Source 4](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/init.mjs) [Source 5](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/studio.mjs) [Source 6](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/src/Root.tsx)

### Demo & examples

Suggested exercise, untested. Stage the same character entering and leaving a room. Check whether the two silhouettes match. [Source 1](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md) [Source 2](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/gemini.mjs) [Source 3](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/film-audio.mjs) [Source 4](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/init.mjs) [Source 5](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/studio.mjs) [Source 6](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/src/Root.tsx)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md) [Source 2](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/gemini.mjs) [Source 3](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/film-audio.mjs) [Source 4](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/init.mjs) [Source 5](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/studio.mjs) [Source 6](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/src/Root.tsx)

1. Review the publisher’s agent installation and select the SVG route. Prepare Node.js 18 or later, FFmpeg and ffprobe.
2. Create a private series project. Check the voice provider and Rhubarb Lip Sync setup before generating dialogue.
### First project

Use a copy of cleared material. [Source 1](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md) [Source 2](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/gemini.mjs) [Source 3](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/film-audio.mjs) [Source 4](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/init.mjs) [Source 5](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/studio.mjs) [Source 6](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/src/Root.tsx)

1. Describe one character and one action. Review the episode plan, puppet design and authorized dialogue before rendering.
2. Preview the Remotion sequence and correct the mouth cues or scene length before exporting.
### Hardware & software

Setup requirements [Source 1](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md) [Source 2](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/gemini.mjs) [Source 3](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/film-audio.mjs) [Source 4](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/init.mjs) [Source 5](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/studio.mjs) [Source 6](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/src/Root.tsx)

- **Hardware:** The total memory, GPU and storage requirements for a finished episode remain undocumented.
- **Software:** Node.js, a compatible agent host, Remotion, Rhubarb Lip Sync and FFmpeg for the 2D path.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/Bilgehano/cutout-story-engine/blob/main/LICENSE) [Source 2](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md) [Source 3](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/gemini.mjs) [Source 4](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/film-audio.mjs) [Source 5](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/init.mjs) [Source 6](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/studio.mjs) [Source 7](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/src/Root.tsx)

- **Code:** MIT
- **Weights:** Check the separate ElevenLabs usage allowance, assistant fees, Remotion terms and permission to use each voice.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A generated episode can change visual proportions between shots. Reuse the same puppet and inspect matching poses across the cut. [Source 1](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md) [Source 2](https://github.com/Bilgehano/cutout-story-engine/commit/c5fedb38a366e2884920a3b7c64733a1c2c500ac)

### Limitations

A generated episode can change visual proportions between shots. Reuse the same puppet and inspect matching poses across the cut. [Source 1](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md) [Source 2](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/gemini.mjs) [Source 3](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/scripts/film-audio.mjs) [Source 4](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/init.mjs) [Source 5](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/scripts/studio.mjs) [Source 6](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/skills/cutout-story-engine/assets/engine/src/Root.tsx)

### Get the tool

- [Repository](https://github.com/Bilgehano/cutout-story-engine)
- [Documentation](https://github.com/Bilgehano/cutout-story-engine/blob/c5fedb38a366e2884920a3b7c64733a1c2c500ac/README.md)

## Cartoon Engine

Motion capture & character animation · Storyboarding, narrative & comics

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

The macOS speech fallback can change pacing. Verify the narration engine and timing on the machine that produces the final export.

Scope: Make a short illustrated product explanation with a consistent narrator.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/razamit/PromotionVideoEngine/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md)
- **Reproducible setup · documented:** Node.js tested at version 26, Python 3.12, FFmpeg and rsync. The documented voice path uses macOS on Apple Silicon. Reproduction unconfirmed. [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/tts_mlx.py) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/voice_engines.mjs) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/scenes/speechBurst.tsx) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/qr/qr_render_flow.mjs) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/captions/WordCaptions.tsx)
- **Maintenance and support · documented:** Revision dated 2026-11-25. Ongoing support is unconfirmed. [Source](https://github.com/razamit/PromotionVideoEngine/commit/e03aa1c6d07b13f16c86b0a148da52b2c236879f)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Check the assistant plan and the selected voice model’s terms and costs. Use only authorized voice and art assets. [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/tts_mlx.py) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/voice_engines.mjs) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/scenes/speechBurst.tsx) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/qr/qr_render_flow.mjs) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/captions/WordCaptions.tsx)

The macOS speech fallback can change pacing. Verify the narration engine and timing on the machine that produces the final export. Source review only. We did not install or run it.

### How it uses AI

A creative assistant coordinates cartoon scenes and narration. The documented voice design option uses Qwen3-TTS to make voices from descriptions. [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/tts_mlx.py) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/voice_engines.mjs) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/scenes/speechBurst.tsx) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/qr/qr_render_flow.mjs) [Source](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/captions/WordCaptions.tsx)

### Introduction

A creative assistant coordinates cartoon scenes and narration. The documented voice design option uses Qwen3-TTS to make voices from descriptions. [Source 1](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md) [Source 2](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/tts_mlx.py) [Source 3](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/voice_engines.mjs) [Source 4](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/scenes/speechBurst.tsx) [Source 5](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/qr/qr_render_flow.mjs) [Source 6](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/captions/WordCaptions.tsx)

### What it is good for

Make a short illustrated product explanation with a consistent narrator. [Source 1](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md) [Source 2](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/tts_mlx.py) [Source 3](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/voice_engines.mjs) [Source 4](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/scenes/speechBurst.tsx) [Source 5](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/qr/qr_render_flow.mjs) [Source 6](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/captions/WordCaptions.tsx)

### Demo & examples

Suggested exercise, untested. Use one sentence and two visual states to see whether the transition falls on the intended word. [Source 1](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md) [Source 2](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/tts_mlx.py) [Source 3](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/voice_engines.mjs) [Source 4](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/scenes/speechBurst.tsx) [Source 5](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/qr/qr_render_flow.mjs) [Source 6](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/captions/WordCaptions.tsx)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md) [Source 2](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/tts_mlx.py) [Source 3](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/voice_engines.mjs) [Source 4](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/scenes/speechBurst.tsx) [Source 5](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/qr/qr_render_flow.mjs) [Source 6](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/captions/WordCaptions.tsx)

1. Review the cartoon-shorts plugin in the publisher’s marketplace. Set up the Node and Python tools for rendering.
2. Prepare the documented Apple Silicon audio environment with mlx-audio for voice synthesis. Confirm the selected voice route before producing the full timeline.
### First project

Use a copy of cleared material. [Source 1](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md) [Source 2](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/tts_mlx.py) [Source 3](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/voice_engines.mjs) [Source 4](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/scenes/speechBurst.tsx) [Source 5](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/qr/qr_render_flow.mjs) [Source 6](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/captions/WordCaptions.tsx)

1. Describe a single original scene and the line to be spoken. Compare the scene plan with the intended framing.
2. Render the sequence or inspect stills from the frame export. Watch the beat where narration changes to a new visual.
### Hardware & software

Setup requirements [Source 1](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md) [Source 2](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/tts_mlx.py) [Source 3](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/voice_engines.mjs) [Source 4](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/scenes/speechBurst.tsx) [Source 5](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/qr/qr_render_flow.mjs) [Source 6](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/captions/WordCaptions.tsx)

- **Hardware:** The publisher estimates about 5 GB of disk space for the voice models. Other model and render needs vary.
- **Software:** Node.js tested at version 26, Python 3.12, FFmpeg and rsync. The documented voice path uses macOS on Apple Silicon.
- **Platforms:** See the documented scope for macOS.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/razamit/PromotionVideoEngine/blob/main/LICENSE) [Source 2](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md) [Source 3](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/tts_mlx.py) [Source 4](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/voice_engines.mjs) [Source 5](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/scenes/speechBurst.tsx) [Source 6](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/qr/qr_render_flow.mjs) [Source 7](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/captions/WordCaptions.tsx)

- **Code:** MIT
- **Weights:** Check the assistant plan and the selected voice model’s terms and costs. Use only authorized voice and art assets.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

The macOS speech fallback can change pacing. Verify the narration engine and timing on the machine that produces the final export. [Source 1](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md) [Source 2](https://github.com/razamit/PromotionVideoEngine/commit/e03aa1c6d07b13f16c86b0a148da52b2c236879f)

### Limitations

The macOS speech fallback can change pacing. Verify the narration engine and timing on the machine that produces the final export. [Source 1](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md) [Source 2](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/tts_mlx.py) [Source 3](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/voice_engines.mjs) [Source 4](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/scenes/speechBurst.tsx) [Source 5](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/scripts/qr/qr_render_flow.mjs) [Source 6](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/engine/src/captions/WordCaptions.tsx)

### Get the tool

- [Repository](https://github.com/razamit/PromotionVideoEngine)
- [Documentation](https://github.com/razamit/PromotionVideoEngine/blob/e03aa1c6d07b13f16c86b0a148da52b2c236879f/README.md)

## VoiceCraft speech converter

Audio, music & voice · Multilingual narration and editable localization

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

A fallback can silently change accent and timing. Keep provider and voice notes with every take.

Scope: Prepare alternative narration takes for a rough cut.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/adarshkesarix/VoiceCraft/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md)
- **Reproducible setup · documented:** Node.js and a browser. The SAPI alternative is specific to Windows. Reproduction unconfirmed. [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/package.json)
- **Maintenance and support · documented:** Revision dated 2026-11-12. Ongoing support is unconfirmed. [Source](https://github.com/adarshkesarix/VoiceCraft/commit/37bd182be7b850d93de5bf9385996db21164e462)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Online voices send text to their providers. Verify permitted use, privacy and charges before uploading a script. Offline SAPI uses installed voices. [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/tts.mjs) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/App.tsx) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/package.json) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/voices.mjs) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/edgeTts.mjs) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useTtsApi.ts) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useAudioRecorder.ts)

A fallback can silently change accent and timing. Keep provider and voice notes with every take. Source review only. We did not install or run it.

### How it uses AI

A local browser interface requests neural narration from Edge TTS and offers Google speech or Windows SAPI as alternatives. [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/tts.mjs) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/App.tsx) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/package.json) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/voices.mjs) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/edgeTts.mjs) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useTtsApi.ts) [Source](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useAudioRecorder.ts)

### Introduction

A local browser interface requests neural narration from Edge TTS and offers Google speech or Windows SAPI as alternatives. [Source 1](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md) [Source 2](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/tts.mjs) [Source 3](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/App.tsx) [Source 4](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/package.json) [Source 5](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/voices.mjs) [Source 6](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/edgeTts.mjs) [Source 7](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useTtsApi.ts) [Source 8](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useAudioRecorder.ts)

### What it is good for

Prepare alternative narration takes for a rough cut. [Source 1](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md) [Source 2](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/tts.mjs) [Source 3](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/App.tsx) [Source 4](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/package.json) [Source 5](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/voices.mjs) [Source 6](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/edgeTts.mjs) [Source 7](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useTtsApi.ts) [Source 8](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useAudioRecorder.ts)

### Demo & examples

Suggested exercise, untested. Include a proper name in a test line and listen for a change in pronunciation. [Source 1](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md) [Source 2](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/tts.mjs) [Source 3](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/App.tsx) [Source 4](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/package.json) [Source 5](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/voices.mjs) [Source 6](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/edgeTts.mjs) [Source 7](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useTtsApi.ts) [Source 8](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useAudioRecorder.ts)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md) [Source 2](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/tts.mjs) [Source 3](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/App.tsx) [Source 4](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/package.json) [Source 5](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/voices.mjs) [Source 6](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/edgeTts.mjs) [Source 7](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useTtsApi.ts) [Source 8](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useAudioRecorder.ts)

1. For the documented Windows 10 or 11 route, check the Node.js setup and review the package dependencies.
2. Use the manual npm install and npm run dev route to start the interface and speech service.
### First project

Use a copy of cleared material. [Source 1](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md) [Source 2](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/tts.mjs) [Source 3](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/App.tsx) [Source 4](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/voices.mjs) [Source 5](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/edgeTts.mjs) [Source 6](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useTtsApi.ts) [Source 7](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useAudioRecorder.ts)

1. Enter a cleared line of narration and select a voice. Check which provider actually answered.
2. Download MP3 or WAV and compare the spoken timing with the edit. Repeat after changing the voice.
### Hardware & software

Setup requirements [Source 1](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md) [Source 2](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/tts.mjs) [Source 3](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/App.tsx) [Source 4](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/package.json) [Source 5](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/voices.mjs) [Source 6](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/edgeTts.mjs) [Source 7](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useTtsApi.ts) [Source 8](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useAudioRecorder.ts)

- **Hardware:** Minimum memory and disk needs were not published for these voice paths.
- **Software:** Node.js and a browser. The SAPI alternative is specific to Windows.
- **Platforms:** See the documented scope for Windows, Browser.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/adarshkesarix/VoiceCraft/blob/main/LICENSE) [Source 2](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md) [Source 3](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/tts.mjs) [Source 4](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/App.tsx) [Source 5](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/package.json) [Source 6](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/voices.mjs) [Source 7](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/edgeTts.mjs) [Source 8](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useTtsApi.ts) [Source 9](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useAudioRecorder.ts)

- **Code:** MIT
- **Weights:** Online voices send text to their providers. Verify permitted use, privacy and charges before uploading a script. Offline SAPI uses installed voices.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A fallback can silently change accent and timing. Keep provider and voice notes with every take. [Source 1](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md) [Source 2](https://github.com/adarshkesarix/VoiceCraft/commit/37bd182be7b850d93de5bf9385996db21164e462)

### Limitations

A fallback can silently change accent and timing. Keep provider and voice notes with every take. [Source 1](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md) [Source 2](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/tts.mjs) [Source 3](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/App.tsx) [Source 4](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/package.json) [Source 5](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/voices.mjs) [Source 6](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/server/edgeTts.mjs) [Source 7](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useTtsApi.ts) [Source 8](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/src/hooks/useAudioRecorder.ts)

### Get the tool

- [Repository](https://github.com/adarshkesarix/VoiceCraft)
- [Documentation](https://github.com/adarshkesarix/VoiceCraft/blob/37bd182be7b850d93de5bf9385996db21164e462/README.md)

## Agent Video Toolkit

Editing, captions & post-production · Accessible media & assistive creation · Audio, music & voice

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

Automatic hardware selection can alter processing speed. Record the selected backend when estimating a longer job.

Scope: Make searchable notes and a first subtitle file for an original interview.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/master/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md)
- **Reproducible setup · documented:** Python 3.12, faster-whisper and FFmpeg tools. The automatic device route can use CUDA or CPU. Reproduction unconfirmed. [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md) [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/requirements.txt) [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/install_skill.py)
- **Maintenance and support · documented:** Revision dated 2026-12-24. Ongoing support is unconfirmed. [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/commit/30de3b7a17bc4b56aa92d13f190f91508c501d94)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Check the chosen Whisper checkpoint and FFmpeg build separately. Downloading weights needs connectivity and storage. Local compute costs vary. [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md) [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/transcribe.py) [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/requirements.txt) [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/install_skill.py)

Automatic hardware selection can alter processing speed. Record the selected backend when estimating a longer job. Source review only. We did not install or run it.

### How it uses AI

Faster Whisper turns local recordings into timestamped text. The toolkit also inspects the recording with FFprobe and supports media preparation with FFmpeg. [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md) [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/transcribe.py) [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/requirements.txt) [Source](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/install_skill.py)

### Introduction

Faster Whisper turns local recordings into timestamped text. The toolkit also inspects the recording with FFprobe and supports media preparation with FFmpeg. [Source 1](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md) [Source 2](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/transcribe.py) [Source 3](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/requirements.txt) [Source 4](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/install_skill.py)

### What it is good for

Make searchable notes and a first subtitle file for an original interview. [Source 1](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md) [Source 2](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/transcribe.py) [Source 3](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/requirements.txt) [Source 4](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/install_skill.py)

### Demo & examples

Suggested exercise, untested. Try a long pause between speakers and check whether either cue occupies that silence. [Source 1](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md) [Source 2](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/transcribe.py) [Source 3](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/requirements.txt) [Source 4](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/install_skill.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md) [Source 2](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/transcribe.py) [Source 3](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/requirements.txt) [Source 4](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/install_skill.py)

1. Prepare the documented Python 3.12 virtual environment and install FFmpeg and FFprobe separately.
2. Follow the transcription setup to obtain the Whisper model. The repository omits large binaries, models and virtual environments.
### First project

Use a copy of cleared material. [Source 1](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md) [Source 2](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/transcribe.py) [Source 3](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/install_skill.py)

1. Use the transcription wrapper with a local recording. Save an SRT file and retain the segment data for edits.
2. Compare the first and last cues with picture. Correct speaker names and check silence boundaries.
### Hardware & software

Setup requirements [Source 1](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md) [Source 2](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/transcribe.py) [Source 3](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/requirements.txt) [Source 4](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/install_skill.py)

- **Hardware:** The publisher describes a CUDA float16 route and a CPU int8 fallback. No general RAM or storage minimum is established.
- **Software:** Python 3.12, faster-whisper and FFmpeg tools. The automatic device route can use CUDA or CPU.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/master/LICENSE) [Source 2](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md) [Source 3](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/transcribe.py) [Source 4](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/requirements.txt) [Source 5](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/install_skill.py)

- **Code:** MIT
- **Weights:** Check the chosen Whisper checkpoint and FFmpeg build separately. Downloading weights needs connectivity and storage. Local compute costs vary.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Total cost is unknown. Budget for hardware, hosting and rights.

### Why it merits attention

Automatic hardware selection can alter processing speed. Record the selected backend when estimating a longer job. [Source 1](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md) [Source 2](https://github.com/Zzz210s/agent-tool-video-toolkit/commit/30de3b7a17bc4b56aa92d13f190f91508c501d94)

### Limitations

Automatic hardware selection can alter processing speed. Record the selected backend when estimating a longer job. [Source 1](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md) [Source 2](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/transcribe.py) [Source 3](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/requirements.txt) [Source 4](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/scripts/install_skill.py)

### Get the tool

- [Repository](https://github.com/Zzz210s/agent-tool-video-toolkit)
- [Documentation](https://github.com/Zzz210s/agent-tool-video-toolkit/blob/30de3b7a17bc4b56aa92d13f190f91508c501d94/README.md)

## CLIP-guided image toolkit

Images & design · Computational art & creative coding

First detailed guide in this library.

### Quality assessment: Quality unverified

A high similarity score can still miss a deliberate asymmetry. Inspect the selected crop and silhouette.

Scope: Compare the way a rough composition survives different generation routes.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/132myh/clip-guided-t2i/blob/main/LICENSE) [Source](https://huggingface.co/stabilityai/sdxl-turbo)
- **Creative results · documented:** The publisher provides comparative scores and peak memory observations for its own sample set. Independent visual comparisons remain open. [Source](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/analysis/generate_figures.py) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/src/models/latent_diffusion.py) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/pyproject.toml) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/infer.py) [Source](https://huggingface.co/stabilityai/sdxl-turbo)
- **Reproducible setup · documented:** Python 3.10 or newer, PyTorch, Diffusers and the optional Gradio interface. Reproduction unconfirmed. [Source](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/pyproject.toml)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/132myh/clip-guided-t2i/releases/tag/v0.2.0) [Source](https://github.com/132myh/clip-guided-t2i/commit/9c449b57705eaf585e0638bfbcdfa14a953276ab)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The SDXL Turbo card lists the SAI noncommercial community license. Check commercial permission and the guidance and ranking models individually. The MIT grant covers the implementation. Model access and GPU time can incur additional cost. [Source](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/analysis/generate_figures.py) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/src/models/latent_diffusion.py) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/pyproject.toml) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/infer.py) [Source](https://huggingface.co/stabilityai/sdxl-turbo)

A high similarity score can still miss a deliberate asymmetry. Inspect the selected crop and silhouette. Source review only. We did not install or run it.

### How it uses AI

The PyTorch pipeline uses CLIP guidance for text-to-image experiments and offers separate editing, sketch and SDXL Turbo routes. PickScore is available for ranking. [Source](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/analysis/generate_figures.py) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/src/models/latent_diffusion.py) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/pyproject.toml) [Source](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/infer.py) [Source](https://huggingface.co/stabilityai/sdxl-turbo)

### Introduction

The PyTorch pipeline uses CLIP guidance for text-to-image experiments and offers separate editing, sketch and SDXL Turbo routes. PickScore is available for ranking. [Source 1](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source 2](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/analysis/generate_figures.py) [Source 3](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/src/models/latent_diffusion.py) [Source 4](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/pyproject.toml) [Source 5](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/infer.py) [Source 6](https://huggingface.co/stabilityai/sdxl-turbo)

### What it is good for

Compare the way a rough composition survives different generation routes. [Source 1](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source 2](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/analysis/generate_figures.py) [Source 3](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/src/models/latent_diffusion.py) [Source 4](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/pyproject.toml) [Source 5](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/infer.py) [Source 6](https://huggingface.co/stabilityai/sdxl-turbo)

### Demo & examples

Suggested exercise, untested. Use a drawing with a small empty corner reserved for type and compare whether the two outputs preserve it. [Source 1](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source 2](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/analysis/generate_figures.py) [Source 3](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/src/models/latent_diffusion.py) [Source 4](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/pyproject.toml) [Source 5](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/infer.py) [Source 6](https://huggingface.co/stabilityai/sdxl-turbo)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source 2](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/analysis/generate_figures.py) [Source 3](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/src/models/latent_diffusion.py) [Source 4](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/pyproject.toml) [Source 5](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/infer.py) [Source 6](https://huggingface.co/stabilityai/sdxl-turbo)

1. Choose a PyTorch build for the target machine and create an environment with Python 3.10 or later.
2. Use the project’s editable installation with the dev extra. Check the selected weight licenses and download locations.
### First project

Use a copy of cleared material. [Source 1](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source 2](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/analysis/generate_figures.py) [Source 3](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/src/models/latent_diffusion.py) [Source 4](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/infer.py) [Source 5](https://huggingface.co/stabilityai/sdxl-turbo)

1. Start app.py for the Gradio interface or use the infer.py sketch example with your own drawing.
2. Compare outlines and negative space before accepting the top-ranked output. Save the model choice and settings with each result.
### Hardware & software

Setup requirements [Source 1](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source 2](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/analysis/generate_figures.py) [Source 3](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/src/models/latent_diffusion.py) [Source 4](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/pyproject.toml) [Source 5](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/infer.py) [Source 6](https://huggingface.co/stabilityai/sdxl-turbo)

- **Hardware:** The benchmark reports different peak GPU memory figures by pipeline. They are observations for specific tests. Minimum RAM and disk space are unknown.
- **Software:** Python 3.10 or newer, PyTorch, Diffusers and the optional Gradio interface.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/132myh/clip-guided-t2i/blob/main/LICENSE) [Source 2](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source 3](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/analysis/generate_figures.py) [Source 4](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/src/models/latent_diffusion.py) [Source 5](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/pyproject.toml) [Source 6](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/infer.py) [Source 7](https://huggingface.co/stabilityai/sdxl-turbo)

- **Code:** MIT
- **Weights:** The SDXL Turbo card lists the SAI noncommercial community license. Check commercial permission and the guidance and ranking models individually. The MIT grant covers the implementation. Model access and GPU time can incur additional cost.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A high similarity score can still miss a deliberate asymmetry. Inspect the selected crop and silhouette. [Source 1](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source 2](https://github.com/132myh/clip-guided-t2i/releases/tag/v0.2.0) [Source 3](https://github.com/132myh/clip-guided-t2i/commit/9c449b57705eaf585e0638bfbcdfa14a953276ab)

### Limitations

A high similarity score can still miss a deliberate asymmetry. Inspect the selected crop and silhouette. [Source 1](https://github.com/132myh/clip-guided-t2i/blob/main/README.md) [Source 2](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/analysis/generate_figures.py) [Source 3](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/src/models/latent_diffusion.py) [Source 4](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/pyproject.toml) [Source 5](https://github.com/132myh/clip-guided-t2i/blob/9c449b57705eaf585e0638bfbcdfa14a953276ab/infer.py) [Source 6](https://huggingface.co/stabilityai/sdxl-turbo)

### Get the tool

- [Repository](https://github.com/132myh/clip-guided-t2i)
- [Documentation](https://github.com/132myh/clip-guided-t2i/blob/main/README.md)

## Comic Translator for Android

Comics lettering and localization · Mobile, edge & on-device creation

First detailed guide in this library.

### Quality assessment: Quality unverified

A cropped bubble can omit context from the previous panel. A quota fallback may produce different wording.

Scope: Read a cleared comic proof in another language while checking the placement of translated balloons.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Holymaiden/comic-translator/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/Holymaiden/comic-translator/blob/main/README.md)
- **Reproducible setup · documented:** An Android native build with Expo and an on-device ONNX detector. The publisher specifies Node.js 22 or newer for development. Reproduction unconfirmed. [Source](https://github.com/Holymaiden/comic-translator/blob/main/README.md) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/package.json)
- **Maintenance and support · documented:** Revision dated 2026-12-23. Ongoing support is unconfirmed. [Source](https://github.com/Holymaiden/comic-translator/commit/6510e5ab9b1f4b7815336686ee488e2d8ba22815)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The Gemini route sends page content to a service. Its fees, quota and data handling are separate. Verify the local models and comic reproduction rights. [Source](https://github.com/Holymaiden/comic-translator/blob/main/README.md) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/gemini.ts) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/detector.ts) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/package.json) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/image-file.ts) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/screens/reader/translation-bar.tsx) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/translate-image.ts)

A cropped bubble can omit context from the previous panel. A quota fallback may produce different wording. Source review only. We did not install or run it.

### How it uses AI

An ONNX model locates speech bubbles on the phone. The app can send individual cutouts to Gemini for translation into Indonesian or English. [Source](https://github.com/Holymaiden/comic-translator/blob/main/README.md) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/gemini.ts) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/detector.ts) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/package.json) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/image-file.ts) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/screens/reader/translation-bar.tsx) [Source](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/translate-image.ts)

### Introduction

An ONNX model locates speech bubbles on the phone. The app can send individual cutouts to Gemini for translation into Indonesian or English. [Source 1](https://github.com/Holymaiden/comic-translator/blob/main/README.md) [Source 2](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/gemini.ts) [Source 3](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/detector.ts) [Source 4](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/package.json) [Source 5](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/image-file.ts) [Source 6](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/screens/reader/translation-bar.tsx) [Source 7](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/translate-image.ts)

### What it is good for

Read a cleared comic proof in another language while checking the placement of translated balloons. [Source 1](https://github.com/Holymaiden/comic-translator/blob/main/README.md) [Source 2](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/gemini.ts) [Source 3](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/detector.ts) [Source 4](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/package.json) [Source 5](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/image-file.ts) [Source 6](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/screens/reader/translation-bar.tsx) [Source 7](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/translate-image.ts)

### Demo & examples

Suggested exercise, untested. Compare the same line in a plain ellipse and a jagged speech balloon. [Source 1](https://github.com/Holymaiden/comic-translator/blob/main/README.md) [Source 2](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/gemini.ts) [Source 3](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/detector.ts) [Source 4](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/package.json) [Source 5](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/image-file.ts) [Source 6](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/screens/reader/translation-bar.tsx) [Source 7](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/translate-image.ts)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/Holymaiden/comic-translator/blob/main/README.md) [Source 2](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/gemini.ts) [Source 3](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/detector.ts) [Source 4](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/package.json) [Source 5](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/image-file.ts) [Source 6](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/screens/reader/translation-bar.tsx) [Source 7](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/translate-image.ts)

1. Prepare Node.js 22 or newer, pnpm and the Android SDK. Bun is listed for tests.
2. Run the documented pnpm install and pnpm android steps for a native build. Review the translation provider settings.
### First project

Use a copy of cleared material. [Source 1](https://github.com/Holymaiden/comic-translator/blob/main/README.md) [Source 2](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/gemini.ts) [Source 3](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/detector.ts) [Source 4](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/image-file.ts) [Source 5](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/screens/reader/translation-bar.tsx) [Source 6](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/translate-image.ts)

1. Open a cleared page and choose the Teks route for individual bubbles. Compare a short line with a long sentence.
2. Inspect the replacement shape and text order. Check which translation engine responded if a quota was reached.
### Hardware & software

Setup requirements [Source 1](https://github.com/Holymaiden/comic-translator/blob/main/README.md) [Source 2](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/gemini.ts) [Source 3](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/detector.ts) [Source 4](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/package.json) [Source 5](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/image-file.ts) [Source 6](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/screens/reader/translation-bar.tsx) [Source 7](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/translate-image.ts)

- **Hardware:** Device RAM, storage and accelerator minima remain unconfirmed.
- **Software:** An Android native build with Expo and an on-device ONNX detector. The publisher specifies Node.js 22 or newer for development.
- **Platforms:** See the documented scope for Android.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/Holymaiden/comic-translator/blob/main/LICENSE) [Source 2](https://github.com/Holymaiden/comic-translator/blob/main/README.md) [Source 3](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/gemini.ts) [Source 4](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/detector.ts) [Source 5](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/package.json) [Source 6](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/image-file.ts) [Source 7](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/screens/reader/translation-bar.tsx) [Source 8](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/translate-image.ts)

- **Code:** MIT
- **Weights:** The Gemini route sends page content to a service. Its fees, quota and data handling are separate. Verify the local models and comic reproduction rights.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A cropped bubble can omit context from the previous panel. A quota fallback may produce different wording. [Source 1](https://github.com/Holymaiden/comic-translator/blob/main/README.md) [Source 2](https://github.com/Holymaiden/comic-translator/commit/6510e5ab9b1f4b7815336686ee488e2d8ba22815)

### Limitations

A cropped bubble can omit context from the previous panel. A quota fallback may produce different wording. [Source 1](https://github.com/Holymaiden/comic-translator/blob/main/README.md) [Source 2](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/gemini.ts) [Source 3](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/detector.ts) [Source 4](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/package.json) [Source 5](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/image-file.ts) [Source 6](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/screens/reader/translation-bar.tsx) [Source 7](https://github.com/Holymaiden/comic-translator/blob/6510e5ab9b1f4b7815336686ee488e2d8ba22815/src/features/translator/translate-image.ts)

### Get the tool

- [Repository](https://github.com/Holymaiden/comic-translator)
- [Documentation](https://github.com/Holymaiden/comic-translator/blob/main/README.md)

## Loupe Studio

Editing, captions & post-production · Video, animation & film · Accessible media & assistive creation

First detailed guide in this library.

### Quality assessment: Quality unverified

The human-readable project is still editable by an agent. Keep a separate copy before allowing automated revisions.

Scope: Edit by transcript and compare an assistant’s suggested cut with a manual edit.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/VANSH3104/Loupe/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/VANSH3104/Loupe/blob/main/README.md)
- **Reproducible setup · documented:** The documentation covers macOS, Windows and Linux setup details. The compositor uses WebGL2. The source route uses FFmpeg libraries. Reproduction unconfirmed. [Source](https://github.com/VANSH3104/Loupe/blob/main/README.md) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/Cargo.toml) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/package.json)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/VANSH3104/Loupe/releases/tag/loupe-0.1.3) [Source](https://github.com/VANSH3104/Loupe/commit/04f4debe82e33b09c738222b1bee39d65de93585)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Check Whisper weights and FFmpeg redistribution terms. The director may use Ollama or a metered provider with separate data policies. [Source](https://github.com/VANSH3104/Loupe/blob/main/README.md) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/scripts/mcp-server.mjs) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/types/models.ts) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/Cargo.toml) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/browser-whisper.ts) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/package.json) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/crates/media/src/captions.rs) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-intent.ts) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-service.ts)

The human-readable project is still editable by an agent. Keep a separate copy before allowing automated revisions. Source review only. We did not install or run it.

### How it uses AI

Local Whisper captioning and a choice of language-model directors work alongside the multitrack editor and WebGL2 compositor. [Source](https://github.com/VANSH3104/Loupe/blob/main/README.md) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/scripts/mcp-server.mjs) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/types/models.ts) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/Cargo.toml) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/browser-whisper.ts) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/package.json) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/crates/media/src/captions.rs) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-intent.ts) [Source](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-service.ts)

### Introduction

Local Whisper captioning and a choice of language-model directors work alongside the multitrack editor and WebGL2 compositor. [Source 1](https://github.com/VANSH3104/Loupe/blob/main/README.md) [Source 2](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/scripts/mcp-server.mjs) [Source 3](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/types/models.ts) [Source 4](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/Cargo.toml) [Source 5](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/browser-whisper.ts) [Source 6](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/package.json) [Source 7](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/crates/media/src/captions.rs) [Source 8](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-intent.ts) [Source 9](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-service.ts)

### What it is good for

Edit by transcript and compare an assistant’s suggested cut with a manual edit. [Source 1](https://github.com/VANSH3104/Loupe/blob/main/README.md) [Source 2](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/scripts/mcp-server.mjs) [Source 3](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/types/models.ts) [Source 4](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/Cargo.toml) [Source 5](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/browser-whisper.ts) [Source 6](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/package.json) [Source 7](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/crates/media/src/captions.rs) [Source 8](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-intent.ts) [Source 9](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-service.ts)

### Demo & examples

Suggested exercise, untested. Shift an edit across a breath and check whether the cue moves with the speech. [Source 1](https://github.com/VANSH3104/Loupe/blob/main/README.md) [Source 2](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/scripts/mcp-server.mjs) [Source 3](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/types/models.ts) [Source 4](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/Cargo.toml) [Source 5](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/browser-whisper.ts) [Source 6](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/package.json) [Source 7](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/crates/media/src/captions.rs) [Source 8](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-intent.ts) [Source 9](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-service.ts)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/VANSH3104/Loupe/blob/main/README.md) [Source 2](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/scripts/mcp-server.mjs) [Source 3](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/types/models.ts) [Source 4](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/Cargo.toml) [Source 5](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/browser-whisper.ts) [Source 6](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/package.json) [Source 7](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/crates/media/src/captions.rs) [Source 8](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-intent.ts) [Source 9](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-service.ts)

1. Review the desktop release for your operating system or follow the documented source build. Check the FFmpeg development requirements for the source route.
2. Prepare a local caption model. Configure an optional director only after reviewing what it will receive.
### First project

Use a copy of cleared material. [Source 1](https://github.com/VANSH3104/Loupe/blob/main/README.md) [Source 2](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/scripts/mcp-server.mjs) [Source 3](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/types/models.ts) [Source 4](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/browser-whisper.ts) [Source 5](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/crates/media/src/captions.rs) [Source 6](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-intent.ts) [Source 7](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-service.ts)

1. Create a separate project for a cleared dialogue clip. Generate captions and compare the cuts against the waveform.
2. Save the project folder, revise a cut manually and check the subtitle timing after reopening.
### Hardware & software

Setup requirements [Source 1](https://github.com/VANSH3104/Loupe/blob/main/README.md) [Source 2](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/scripts/mcp-server.mjs) [Source 3](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/types/models.ts) [Source 4](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/Cargo.toml) [Source 5](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/browser-whisper.ts) [Source 6](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/package.json) [Source 7](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/crates/media/src/captions.rs) [Source 8](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-intent.ts) [Source 9](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-service.ts)

- **Hardware:** Model size and timeline resolution affect resource use. Minimum RAM, VRAM and storage are not confirmed.
- **Software:** The documentation covers macOS, Windows and Linux setup details. The compositor uses WebGL2. The source route uses FFmpeg libraries.
- **Platforms:** See the documented scope for macOS, Windows, Linux.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/VANSH3104/Loupe/blob/main/LICENSE) [Source 2](https://github.com/VANSH3104/Loupe/blob/main/README.md) [Source 3](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/scripts/mcp-server.mjs) [Source 4](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/types/models.ts) [Source 5](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/Cargo.toml) [Source 6](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/browser-whisper.ts) [Source 7](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/package.json) [Source 8](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/crates/media/src/captions.rs) [Source 9](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-intent.ts) [Source 10](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-service.ts)

- **Code:** MIT
- **Weights:** Check Whisper weights and FFmpeg redistribution terms. The director may use Ollama or a metered provider with separate data policies.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

The human-readable project is still editable by an agent. Keep a separate copy before allowing automated revisions. [Source 1](https://github.com/VANSH3104/Loupe/blob/main/README.md) [Source 2](https://github.com/VANSH3104/Loupe/releases/tag/loupe-0.1.3) [Source 3](https://github.com/VANSH3104/Loupe/commit/04f4debe82e33b09c738222b1bee39d65de93585)

### Limitations

The human-readable project is still editable by an agent. Keep a separate copy before allowing automated revisions. [Source 1](https://github.com/VANSH3104/Loupe/blob/main/README.md) [Source 2](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/scripts/mcp-server.mjs) [Source 3](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/types/models.ts) [Source 4](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/Cargo.toml) [Source 5](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/browser-whisper.ts) [Source 6](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/package.json) [Source 7](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/crates/media/src/captions.rs) [Source 8](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-intent.ts) [Source 9](https://github.com/VANSH3104/Loupe/blob/04f4debe82e33b09c738222b1bee39d65de93585/apps/web/src/lib/ai-service.ts)

### Get the tool

- [Repository](https://github.com/VANSH3104/Loupe)
- [Documentation](https://github.com/VANSH3104/Loupe/blob/main/README.md)

## Biline

Accessible media & assistive creation · Editing, captions & post-production · Multilingual narration and editable localization

First detailed guide in this library.

### Quality assessment: Quality unverified

A local model can misread names and an automatic rewrite can conceal the mistake. Compare both lines with the original speech.

Scope: Proof a bilingual interview while keeping the two text layers visually consistent.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/YIFO98/Biline/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/YIFO98/Biline/blob/main/README.md)
- **Reproducible setup · documented:** macOS 14 or later on Apple Silicon. The package targets Swift tools 5.9 and recommends a matching Xcode installation. Reproduction unconfirmed. [Source](https://github.com/YIFO98/Biline/blob/main/README.md) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/scripts/build-app.sh)
- **Maintenance and support · documented:** Revision dated 2026-12-24. Ongoing support is unconfirmed. [Source](https://github.com/YIFO98/Biline/releases/tag/v0.2.0) [Source](https://github.com/YIFO98/Biline/commit/2eb23bb5170eb894ed5b1811883ee08c0d997a6d)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Local transcription and optional provider-based polishing have different requirements. Check model terms, charges and handling of unpublished dialogue. [Source](https://github.com/YIFO98/Biline/blob/main/README.md) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/Models.swift) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/SegmentationAndQC.swift) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Package.swift) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/WhisperModelManager.swift) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/scripts/build-app.sh) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/StylePreviewImage.swift) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/TranslationService.swift) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/BatchPipelineModels.swift)

A local model can misread names and an automatic rewrite can conceal the mistake. Compare both lines with the original speech. Source review only. We did not install or run it.

### How it uses AI

A native subtitle workbench manages offline Whisper models and offers model-assisted polishing for bilingual lines. [Source](https://github.com/YIFO98/Biline/blob/main/README.md) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/Models.swift) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/SegmentationAndQC.swift) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Package.swift) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/WhisperModelManager.swift) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/scripts/build-app.sh) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/StylePreviewImage.swift) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/TranslationService.swift) [Source](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/BatchPipelineModels.swift)

### Introduction

A native subtitle workbench manages offline Whisper models and offers model-assisted polishing for bilingual lines. [Source 1](https://github.com/YIFO98/Biline/blob/main/README.md) [Source 2](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/Models.swift) [Source 3](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/SegmentationAndQC.swift) [Source 4](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Package.swift) [Source 5](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/WhisperModelManager.swift) [Source 6](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/scripts/build-app.sh) [Source 7](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/StylePreviewImage.swift) [Source 8](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/TranslationService.swift) [Source 9](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/BatchPipelineModels.swift)

### What it is good for

Proof a bilingual interview while keeping the two text layers visually consistent. [Source 1](https://github.com/YIFO98/Biline/blob/main/README.md) [Source 2](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/Models.swift) [Source 3](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/SegmentationAndQC.swift) [Source 4](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Package.swift) [Source 5](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/WhisperModelManager.swift) [Source 6](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/scripts/build-app.sh) [Source 7](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/StylePreviewImage.swift) [Source 8](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/TranslationService.swift) [Source 9](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/BatchPipelineModels.swift)

### Demo & examples

Suggested exercise, untested. Preview a long place name in portrait and landscape framing. [Source 1](https://github.com/YIFO98/Biline/blob/main/README.md) [Source 2](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/Models.swift) [Source 3](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/SegmentationAndQC.swift) [Source 4](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Package.swift) [Source 5](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/WhisperModelManager.swift) [Source 6](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/scripts/build-app.sh) [Source 7](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/StylePreviewImage.swift) [Source 8](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/TranslationService.swift) [Source 9](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/BatchPipelineModels.swift)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/YIFO98/Biline/blob/main/README.md) [Source 2](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/Models.swift) [Source 3](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/SegmentationAndQC.swift) [Source 4](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Package.swift) [Source 5](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/WhisperModelManager.swift) [Source 6](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/scripts/build-app.sh) [Source 7](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/StylePreviewImage.swift) [Source 8](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/TranslationService.swift) [Source 9](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/BatchPipelineModels.swift)

1. Prepare the documented Apple Silicon build with the target SDK and Swift toolchain.
2. Review the project’s offline preview build instructions and configure a local Whisper model in settings.
### First project

Use a copy of cleared material. [Source 1](https://github.com/YIFO98/Biline/blob/main/README.md) [Source 2](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/Models.swift) [Source 3](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/SegmentationAndQC.swift) [Source 4](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Package.swift) [Source 5](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/WhisperModelManager.swift) [Source 6](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/scripts/build-app.sh) [Source 7](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/StylePreviewImage.swift) [Source 8](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/TranslationService.swift) [Source 9](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/BatchPipelineModels.swift)

1. Drop in one authorized clip for the single-video workbench. Generate timed text and compare it with the spoken language.
2. Set the order of the two languages and preview the font layout before exporting a working copy.
### Hardware & software

Setup requirements [Source 1](https://github.com/YIFO98/Biline/blob/main/README.md) [Source 2](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/Models.swift) [Source 3](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/SegmentationAndQC.swift) [Source 4](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Package.swift) [Source 5](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/WhisperModelManager.swift) [Source 6](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/scripts/build-app.sh) [Source 7](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/StylePreviewImage.swift) [Source 8](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/TranslationService.swift) [Source 9](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/BatchPipelineModels.swift)

- **Hardware:** Minimum RAM and available storage for the chosen Whisper model and renders remain unconfirmed.
- **Software:** macOS 14 or later on Apple Silicon. The package targets Swift tools 5.9 and recommends a matching Xcode installation.
- **Platforms:** See the documented scope for macOS.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/YIFO98/Biline/blob/main/LICENSE) [Source 2](https://github.com/YIFO98/Biline/blob/main/README.md) [Source 3](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/Models.swift) [Source 4](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/SegmentationAndQC.swift) [Source 5](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Package.swift) [Source 6](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/WhisperModelManager.swift) [Source 7](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/scripts/build-app.sh) [Source 8](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/StylePreviewImage.swift) [Source 9](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/TranslationService.swift) [Source 10](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/BatchPipelineModels.swift)

- **Code:** MIT
- **Weights:** Local transcription and optional provider-based polishing have different requirements. Check model terms, charges and handling of unpublished dialogue.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A local model can misread names and an automatic rewrite can conceal the mistake. Compare both lines with the original speech. [Source 1](https://github.com/YIFO98/Biline/blob/main/README.md) [Source 2](https://github.com/YIFO98/Biline/releases/tag/v0.2.0) [Source 3](https://github.com/YIFO98/Biline/commit/2eb23bb5170eb894ed5b1811883ee08c0d997a6d)

### Limitations

A local model can misread names and an automatic rewrite can conceal the mistake. Compare both lines with the original speech. [Source 1](https://github.com/YIFO98/Biline/blob/main/README.md) [Source 2](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/Models.swift) [Source 3](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/SegmentationAndQC.swift) [Source 4](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Package.swift) [Source 5](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/WhisperModelManager.swift) [Source 6](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/scripts/build-app.sh) [Source 7](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/StylePreviewImage.swift) [Source 8](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/TranslationService.swift) [Source 9](https://github.com/YIFO98/Biline/blob/2eb23bb5170eb894ed5b1811883ee08c0d997a6d/Sources/BilineCore/BatchPipelineModels.swift)

### Get the tool

- [Repository](https://github.com/YIFO98/Biline)
- [Documentation](https://github.com/YIFO98/Biline/blob/main/README.md)

## Browser video object removal

VFX, compositing & relighting · Video, animation & film · Browser tools & web media

First detailed guide in this library.

### Quality assessment: Quality unverified

The second pass relies on the first pass masks. A missed object or inconsistent edge can flicker when played back.

Scope: Remove a small moving distraction from a locked-off shot without uploading the original clip.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Compared the complete AGPL-3.0 text with the publisher reference, including redistribution, source, modification and disclaimer provisions. The remote network provision applies to modified versions. [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md)
- **Reproducible setup · documented:** Chrome or Edge with WebGPU recommended. The application includes ONNX Runtime Web. The local server example uses Python 3. Reproduction unconfirmed. [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md) [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/render.js) [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/detector.js) [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/inpaint.js)
- **Maintenance and support · documented:** Revision dated 2026-12-22. Ongoing support is unconfirmed. [Source](https://github.com/deccolquitt/inpaintingobjectdetection/commit/33d7afccb80a55169384f93f821e6418f079a066)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Check the two model files and vendored runtime separately from the AGPL software. Local execution still uses device resources. [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md) [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/render.js) [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/detector.js) [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/inpaint.js)

The second pass relies on the first pass masks. A missed object or inconsistent edge can flicker when played back. Source review only. We did not install or run it.

### How it uses AI

YOLOv8n-seg predicts masks across a clip and MI-GAN fills the masked regions in a second pass with ONNX Runtime Web. [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md) [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/render.js) [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/detector.js) [Source](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/inpaint.js)

### Introduction

YOLOv8n-seg predicts masks across a clip and MI-GAN fills the masked regions in a second pass with ONNX Runtime Web. [Source 1](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md) [Source 2](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/render.js) [Source 3](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/detector.js) [Source 4](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/inpaint.js)

### What it is good for

Remove a small moving distraction from a locked-off shot without uploading the original clip. [Source 1](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md) [Source 2](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/render.js) [Source 3](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/detector.js) [Source 4](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/inpaint.js)

### Demo & examples

Suggested exercise, untested. Try a small item crossing a repeating fence pattern and watch for broken lines. [Source 1](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md) [Source 2](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/render.js) [Source 3](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/detector.js) [Source 4](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/inpaint.js)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md) [Source 2](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/render.js) [Source 3](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/detector.js) [Source 4](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/inpaint.js)

1. Obtain the source and check its model files. Use the documented local Python web server on port 3200.
2. Open the served page in a supported browser and check WebGPU availability and the initial model download.
### First project

Use a copy of cleared material. [Source 1](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md) [Source 2](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/render.js) [Source 3](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/detector.js) [Source 4](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/inpaint.js)

1. Load a cleared copy of the shot. Inspect the detected objects before committing to removal.
2. Play through the filled region and inspect frames immediately before and after an occlusion.
### Hardware & software

Setup requirements [Source 1](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md) [Source 2](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/render.js) [Source 3](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/detector.js) [Source 4](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/inpaint.js)

- **Hardware:** The author estimates a 40 MB first download. Full GPU, RAM and render storage requirements are unconfirmed.
- **Software:** Chrome or Edge with WebGPU recommended. The application includes ONNX Runtime Web. The local server example uses Python 3.
- **Platforms:** See the documented scope for Browser.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/LICENSE) [Source 2](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md) [Source 3](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/render.js) [Source 4](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/detector.js) [Source 5](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/inpaint.js)

- **Code:** AGPL-3.0
- **Weights:** Check the two model files and vendored runtime separately from the AGPL software. Local execution still uses device resources.
- **Commercial:** Check corresponding source duties for distribution and for remote users of a modified network service. Check model, service and media rights separately.
- **Cost:** Total cost is unknown. Budget for hardware, hosting and rights.

### Why it merits attention

The second pass relies on the first pass masks. A missed object or inconsistent edge can flicker when played back. [Source 1](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md) [Source 2](https://github.com/deccolquitt/inpaintingobjectdetection/commit/33d7afccb80a55169384f93f821e6418f079a066)

### Limitations

The second pass relies on the first pass masks. A missed object or inconsistent edge can flicker when played back. [Source 1](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md) [Source 2](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/render.js) [Source 3](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/detector.js) [Source 4](https://github.com/deccolquitt/inpaintingobjectdetection/blob/33d7afccb80a55169384f93f821e6418f079a066/inpaint.js)

### Get the tool

- [Repository](https://github.com/deccolquitt/inpaintingobjectdetection)
- [Documentation](https://github.com/deccolquitt/inpaintingobjectdetection/blob/main/README.md)

## Waraq

Creative publishing & presentation · Archives, media restoration & collections · Mobile, edge & on-device creation

First detailed guide in this library.

### Quality assessment: Quality unverified

OCR can reverse reading order in mixed-script layouts. Preserve page images for human review.

Scope: Index a bilingual art booklet while keeping the original page images accessible.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Compared the complete AGPL-3.0 text with the publisher reference, including redistribution, source, modification and disclaimer provisions. The remote network provision applies to modified versions. [Source](https://github.com/d7omdev/waraq/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/d7omdev/waraq/blob/main/README.md)
- **Reproducible setup · documented:** Docker Compose on amd64 or arm64 with a browser client. The scanner needs secure camera access. Reproduction unconfirmed. [Source](https://github.com/d7omdev/waraq/blob/main/README.md) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/package.json)
- **Maintenance and support · documented:** Revision dated 2026-12-25. Ongoing support is unconfirmed. [Source](https://github.com/d7omdev/waraq/releases/tag/v0.1.0) [Source](https://github.com/d7omdev/waraq/commit/ce33178a743cfd47d4154642b591fcec2df4a72f)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Check OCR language data and the separate PDF components. The AGPL applies to the application. Storage, hosting and HTTPS may have costs. [Source](https://github.com/d7omdev/waraq/blob/main/README.md) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr.ts) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/render.ts) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/package.json) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-drive.ts) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/share-model.ts) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-maintenance.ts)

OCR can reverse reading order in mixed-script layouts. Preserve page images for human review. Source review only. We did not install or run it.

### How it uses AI

OCRmyPDF and Tesseract create searchable text layers for scans, with Arabic and English configured by default. [Source](https://github.com/d7omdev/waraq/blob/main/README.md) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr.ts) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/render.ts) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/package.json) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-drive.ts) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/share-model.ts) [Source](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-maintenance.ts)

### Introduction

OCRmyPDF and Tesseract create searchable text layers for scans, with Arabic and English configured by default. [Source 1](https://github.com/d7omdev/waraq/blob/main/README.md) [Source 2](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr.ts) [Source 3](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/render.ts) [Source 4](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/package.json) [Source 5](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-drive.ts) [Source 6](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/share-model.ts) [Source 7](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-maintenance.ts)

### What it is good for

Index a bilingual art booklet while keeping the original page images accessible. [Source 1](https://github.com/d7omdev/waraq/blob/main/README.md) [Source 2](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr.ts) [Source 3](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/render.ts) [Source 4](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/package.json) [Source 5](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-drive.ts) [Source 6](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/share-model.ts) [Source 7](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-maintenance.ts)

### Demo & examples

Suggested exercise, untested. Find a name printed once in Arabic and once in English and test both spellings. [Source 1](https://github.com/d7omdev/waraq/blob/main/README.md) [Source 2](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr.ts) [Source 3](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/render.ts) [Source 4](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/package.json) [Source 5](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-drive.ts) [Source 6](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/share-model.ts) [Source 7](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-maintenance.ts)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/d7omdev/waraq/blob/main/README.md) [Source 2](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr.ts) [Source 3](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/render.ts) [Source 4](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/package.json) [Source 5](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-drive.ts) [Source 6](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/share-model.ts) [Source 7](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-maintenance.ts)

1. Prepare Docker Engine and the Compose plugin on a supported architecture. Review the document storage location and permissions.
2. Start the documented Compose build. Use a secure HTTPS origin for phone camera access.
### First project

Use a copy of cleared material. [Source 1](https://github.com/d7omdev/waraq/blob/main/README.md) [Source 2](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr.ts) [Source 3](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/render.ts) [Source 4](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-drive.ts) [Source 5](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/share-model.ts) [Source 6](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-maintenance.ts)

1. Import a cleared page or photograph it with the phone. Wait for the background OCR job.
2. Search for words from each script and compare the recovered line order against the stored PDF.
### Hardware & software

Setup requirements [Source 1](https://github.com/d7omdev/waraq/blob/main/README.md) [Source 2](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr.ts) [Source 3](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/render.ts) [Source 4](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/package.json) [Source 5](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-drive.ts) [Source 6](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/share-model.ts) [Source 7](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-maintenance.ts)

- **Hardware:** The publisher lists about 2 GB RAM. Disk use grows with stored PDFs and their index. GPU requirements are unspecified.
- **Software:** Docker Compose on amd64 or arm64 with a browser client. The scanner needs secure camera access.
- **Platforms:** See the documented scope for Browser.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/d7omdev/waraq/blob/main/LICENSE) [Source 2](https://github.com/d7omdev/waraq/blob/main/README.md) [Source 3](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr.ts) [Source 4](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/render.ts) [Source 5](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/package.json) [Source 6](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-drive.ts) [Source 7](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/share-model.ts) [Source 8](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-maintenance.ts)

- **Code:** AGPL-3.0
- **Weights:** Check OCR language data and the separate PDF components. The AGPL applies to the application. Storage, hosting and HTTPS may have costs.
- **Commercial:** Check corresponding source duties for distribution and for remote users of a modified network service. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

OCR can reverse reading order in mixed-script layouts. Preserve page images for human review. [Source 1](https://github.com/d7omdev/waraq/blob/main/README.md) [Source 2](https://github.com/d7omdev/waraq/releases/tag/v0.1.0) [Source 3](https://github.com/d7omdev/waraq/commit/ce33178a743cfd47d4154642b591fcec2df4a72f)

### Limitations

OCR can reverse reading order in mixed-script layouts. Preserve page images for human review. [Source 1](https://github.com/d7omdev/waraq/blob/main/README.md) [Source 2](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr.ts) [Source 3](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/render.ts) [Source 4](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/package.json) [Source 5](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-drive.ts) [Source 6](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/share-model.ts) [Source 7](https://github.com/d7omdev/waraq/blob/ce33178a743cfd47d4154642b591fcec2df4a72f/src/lib/server/ocr-maintenance.ts)

### Get the tool

- [Repository](https://github.com/d7omdev/waraq)
- [Documentation](https://github.com/d7omdev/waraq/blob/main/README.md)

## Video Depth Blender

3D, reconstruction & assets · Video, animation & film · VFX, compositing & relighting

First detailed guide in this library.

### Quality assessment: Quality unverified

The camera is assumed and the depth is relative. Hidden surfaces and actual physical dimensions cannot be recovered from these meshes.

Scope: Try a small parallax shift or depth-dependent grade on a locked shot.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/zjinh/Video-Depth-Blender/blob/main/LICENSE) [Source](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [Source](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512)
- **Creative results · documented:** The publisher shows source frames, gray mesh renderings and an export for the original camera. Large viewpoint changes remain unverified. [Source](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/render.py) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/inference.py) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/requirements.txt) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/run.py) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/scene.py) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/Start.cmd) [Source](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [Source](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512)
- **Reproducible setup · documented:** Python 3.12 recommended, ONNX Runtime CPU, Blender and FFmpeg. The Windows graphical selector also requires Tk and Python Launcher. Reproduction unconfirmed. [Source](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/requirements.txt) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/Start.cmd)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/zjinh/Video-Depth-Blender/releases/tag/v0.1.0) [Source](https://github.com/zjinh/Video-Depth-Blender/commit/7250578af96c6b9d530ddb92ec7df8fe8d63080b)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The publisher identifies Apache 2.0 for the upstream Small model. The optional SegFormer path has separate restrictive terms. Confirm the converted weights and compute costs before commercial work. [Source](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/render.py) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/inference.py) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/requirements.txt) [Source](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [Source](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/run.py) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/scene.py) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/Start.cmd)

The camera is assumed and the depth is relative. Hidden surfaces and actual physical dimensions cannot be recovered from these meshes. Source review only. We did not install or run it.

### How it uses AI

Depth Anything V2 Small estimates relative depth. The workflow turns frame textures and depth into animated Blender meshes for shot-level editing. [Source](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/render.py) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/inference.py) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/requirements.txt) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/run.py) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/scene.py) [Source](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/Start.cmd) [Source](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [Source](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512)

### Introduction

Depth Anything V2 Small estimates relative depth. The workflow turns frame textures and depth into animated Blender meshes for shot-level editing. [Source 1](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source 2](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/render.py) [Source 3](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/inference.py) [Source 4](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/requirements.txt) [Source 5](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/run.py) [Source 6](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/scene.py) [Source 7](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/Start.cmd) [Source 8](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [Source 9](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512)

### What it is good for

Try a small parallax shift or depth-dependent grade on a locked shot. [Source 1](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source 2](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/render.py) [Source 3](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/inference.py) [Source 4](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/requirements.txt) [Source 5](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/run.py) [Source 6](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/scene.py) [Source 7](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/Start.cmd) [Source 8](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [Source 9](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512)

### Demo & examples

Suggested exercise, untested. Move the view a little sideways at a doorway and locate the first gap in the reconstructed background. [Source 1](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source 2](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/render.py) [Source 3](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/inference.py) [Source 4](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/requirements.txt) [Source 5](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/run.py) [Source 6](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/scene.py) [Source 7](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/Start.cmd) [Source 8](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [Source 9](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source 2](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/render.py) [Source 3](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/inference.py) [Source 4](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/requirements.txt) [Source 5](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/run.py) [Source 6](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/scene.py) [Source 7](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/Start.cmd) [Source 8](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [Source 9](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512)

1. Prepare Python 3.10 through 3.13, Blender 5.3.1 and FFmpeg with ffprobe and libx264. Check the dependency file.
2. Use a writable project folder and the launcher documented for macOS or Windows. Start with the default depth route.
### First project

Use a copy of cleared material. [Source 1](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source 2](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/render.py) [Source 3](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/inference.py) [Source 4](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/run.py) [Source 5](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/scene.py) [Source 6](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/Start.cmd) [Source 7](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [Source 8](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512)

1. Choose a short clip and inspect the grouped meshes at the source camera before making a small move.
2. Compare the render with the original, especially near an occluding edge. Keep the audio separately for the documented silent MP4 route.
### Hardware & software

Setup requirements [Source 1](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source 2](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/render.py) [Source 3](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/inference.py) [Source 4](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/requirements.txt) [Source 5](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/run.py) [Source 6](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/scene.py) [Source 7](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/Start.cmd) [Source 8](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [Source 9](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512)

- **Hardware:** The publisher estimates a 99 MB depth model download. Mesh cache, rendering and working memory requirements depend on the shot.
- **Software:** Python 3.12 recommended, ONNX Runtime CPU, Blender and FFmpeg. The Windows graphical selector also requires Tk and Python Launcher.
- **Platforms:** See the documented scope for Windows.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/zjinh/Video-Depth-Blender/blob/main/LICENSE) [Source 2](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source 3](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/render.py) [Source 4](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/inference.py) [Source 5](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/requirements.txt) [Source 6](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [Source 7](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512) [Source 8](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/run.py) [Source 9](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/scene.py) [Source 10](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/Start.cmd)

- **Code:** MIT
- **Weights:** The publisher identifies Apache 2.0 for the upstream Small model. The optional SegFormer path has separate restrictive terms. Confirm the converted weights and compute costs before commercial work.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

The camera is assumed and the depth is relative. Hidden surfaces and actual physical dimensions cannot be recovered from these meshes. [Source 1](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source 2](https://github.com/zjinh/Video-Depth-Blender/releases/tag/v0.1.0) [Source 3](https://github.com/zjinh/Video-Depth-Blender/commit/7250578af96c6b9d530ddb92ec7df8fe8d63080b)

### Limitations

The camera is assumed and the depth is relative. Hidden surfaces and actual physical dimensions cannot be recovered from these meshes. [Source 1](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md) [Source 2](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/render.py) [Source 3](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/inference.py) [Source 4](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/requirements.txt) [Source 5](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/run.py) [Source 6](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/scene.py) [Source 7](https://github.com/zjinh/Video-Depth-Blender/blob/7250578af96c6b9d530ddb92ec7df8fe8d63080b/Start.cmd) [Source 8](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) [Source 9](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512)

### Get the tool

- [Repository](https://github.com/zjinh/Video-Depth-Blender)
- [Documentation](https://github.com/zjinh/Video-Depth-Blender/blob/main/README.md)

## LabCue

Accessible media & assistive creation · Creative learning & authoring · Video, animation & film

First detailed guide in this library.

### Quality assessment: Quality unverified

An on-screen change can be incidental. Ask a listener whether the description explains the task without obscuring narration.

Scope: Write concise audio descriptions for a screen-recorded lesson.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/HuMaN-OG/LabCue/blob/main/LICENSE)
- **Creative results · documented:** A publisher-supplied tutorial illustrates the cue inspector. Independent accessibility outcomes remain unverified. [Source](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/app.py) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/media.py) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/requirements.txt) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/engine.py) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/vision.py) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/exports.py)
- **Reproducible setup · documented:** Docker Compose or a Python FastAPI backend and a built frontend. Local options include faster-whisper and Tesseract. Reproduction unconfirmed. [Source](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/requirements.txt)
- **Maintenance and support · documented:** Revision dated 2026-12-15. Ongoing support is unconfirmed. [Source](https://github.com/HuMaN-OG/LabCue/commit/d5a174d8f4fd2ada256efe2c82574d087e7aa906)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Model files and OCR data have separate terms. Azure Speech and Vision are optional metered services. Review access to captured screens first. [Source](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/app.py) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/media.py) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/requirements.txt) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/engine.py) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/vision.py) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/exports.py)

An on-screen change can be incidental. Ask a listener whether the description explains the task without obscuring narration. Source review only. We did not install or run it.

### How it uses AI

Offline speech recognition and OCR help locate important visual steps that a tutorial narrator did not describe. The inspector compares before and after frames. [Source](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/app.py) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/media.py) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/requirements.txt) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/engine.py) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/vision.py) [Source](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/exports.py)

### Introduction

Offline speech recognition and OCR help locate important visual steps that a tutorial narrator did not describe. The inspector compares before and after frames. [Source 1](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source 2](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/app.py) [Source 3](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/media.py) [Source 4](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/requirements.txt) [Source 5](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/engine.py) [Source 6](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/vision.py) [Source 7](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/exports.py)

### What it is good for

Write concise audio descriptions for a screen-recorded lesson. [Source 1](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source 2](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/app.py) [Source 3](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/media.py) [Source 4](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/requirements.txt) [Source 5](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/engine.py) [Source 6](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/vision.py) [Source 7](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/exports.py)

### Demo & examples

Suggested exercise, untested. Mute the visual display after learning the layout and check whether the narration identifies the selected filter. [Source 1](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source 2](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/app.py) [Source 3](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/media.py) [Source 4](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/requirements.txt) [Source 5](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/engine.py) [Source 6](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/vision.py) [Source 7](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/exports.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source 2](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/app.py) [Source 3](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/media.py) [Source 4](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/requirements.txt) [Source 5](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/engine.py) [Source 6](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/vision.py) [Source 7](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/exports.py)

1. Use the documented Docker Compose build or prepare the frontend with npm and the Python backend from its requirements.
2. Open the local studio and choose the worked example before using any private screen recording.
### First project

Use a copy of cleared material. [Source 1](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source 2](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/app.py) [Source 3](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/media.py) [Source 4](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/engine.py) [Source 5](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/vision.py) [Source 6](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/exports.py)

1. Compare the transcript with the paired frames when a filter changes. Check the OCR differences alongside the original image.
2. Draft a description of the missing action and listen for collisions with the spoken explanation.
### Hardware & software

Setup requirements [Source 1](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source 2](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/app.py) [Source 3](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/media.py) [Source 4](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/requirements.txt) [Source 5](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/engine.py) [Source 6](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/vision.py) [Source 7](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/exports.py)

- **Hardware:** The example runs for 24 seconds. Minimum RAM, GPU and disk space for a full lesson remain unconfirmed.
- **Software:** Docker Compose or a Python FastAPI backend and a built frontend. Local options include faster-whisper and Tesseract.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/HuMaN-OG/LabCue/blob/main/LICENSE) [Source 2](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source 3](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/app.py) [Source 4](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/media.py) [Source 5](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/requirements.txt) [Source 6](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/engine.py) [Source 7](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/vision.py) [Source 8](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/exports.py)

- **Code:** MIT
- **Weights:** Model files and OCR data have separate terms. Azure Speech and Vision are optional metered services. Review access to captured screens first.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

An on-screen change can be incidental. Ask a listener whether the description explains the task without obscuring narration. [Source 1](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source 2](https://github.com/HuMaN-OG/LabCue/commit/d5a174d8f4fd2ada256efe2c82574d087e7aa906)

### Limitations

An on-screen change can be incidental. Ask a listener whether the description explains the task without obscuring narration. [Source 1](https://github.com/HuMaN-OG/LabCue/blob/main/README.md) [Source 2](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/app.py) [Source 3](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/media.py) [Source 4](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/requirements.txt) [Source 5](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/engine.py) [Source 6](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/vision.py) [Source 7](https://github.com/HuMaN-OG/LabCue/blob/d5a174d8f4fd2ada256efe2c82574d087e7aa906/exports.py)

### Get the tool

- [Repository](https://github.com/HuMaN-OG/LabCue)
- [Documentation](https://github.com/HuMaN-OG/LabCue/blob/main/README.md)

## LocalioSound Studio

Audio, music & voice · Dialogue isolation and multitrack repair

First detailed guide in this library.

### Quality assessment: Quality unverified

A successful export can come from the fallback. Record the processing route before drawing conclusions about separation quality.

Scope: Prepare isolated layers of your own recordings for rearrangement and comparison.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/bradacz/localiosoundapp/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/bradacz/localiosoundapp/blob/main/README.md)
- **Reproducible setup · documented:** The publisher lists macOS, Windows and Linux. The optional neural path needs a separate Demucs CLI. Reproduction unconfirmed. [Source](https://github.com/bradacz/localiosoundapp/blob/main/README.md) [Source](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/Cargo.toml)
- **Maintenance and support · documented:** Revision dated 2026-12-25. Ongoing support is unconfirmed. [Source](https://github.com/bradacz/localiosoundapp/commit/ea8dc28726bf536083727cff5d2d9d0657024652)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Check Demucs model terms and source recording permissions separately. The optional cloud services can incur additional charges. [Source](https://github.com/bradacz/localiosoundapp/blob/main/README.md) [Source](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/src/audio.rs) [Source](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/app/src/lib/audio-engine.ts) [Source](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/Cargo.toml)

A successful export can come from the fallback. Record the processing route before drawing conclusions about separation quality. Source review only. We did not install or run it.

### How it uses AI

The desktop studio can call a local Demucs installation for four-stem separation. A separate Rust signal-processing path is available when the neural tool is absent. [Source](https://github.com/bradacz/localiosoundapp/blob/main/README.md) [Source](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/src/audio.rs) [Source](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/app/src/lib/audio-engine.ts) [Source](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/Cargo.toml)

### Introduction

The desktop studio can call a local Demucs installation for four-stem separation. A separate Rust signal-processing path is available when the neural tool is absent. [Source 1](https://github.com/bradacz/localiosoundapp/blob/main/README.md) [Source 2](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/src/audio.rs) [Source 3](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/app/src/lib/audio-engine.ts) [Source 4](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/Cargo.toml)

### What it is good for

Prepare isolated layers of your own recordings for rearrangement and comparison. [Source 1](https://github.com/bradacz/localiosoundapp/blob/main/README.md) [Source 2](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/src/audio.rs) [Source 3](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/app/src/lib/audio-engine.ts) [Source 4](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/Cargo.toml)

### Demo & examples

Suggested exercise, untested. Compare a low-level room sound under speech before and after separation. [Source 1](https://github.com/bradacz/localiosoundapp/blob/main/README.md) [Source 2](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/src/audio.rs) [Source 3](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/app/src/lib/audio-engine.ts) [Source 4](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/Cargo.toml)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/bradacz/localiosoundapp/blob/main/README.md) [Source 2](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/src/audio.rs) [Source 3](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/app/src/lib/audio-engine.ts) [Source 4](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/Cargo.toml)

1. Use the documented desktop build or a compatible release. The source route uses Tauri, Rust and a React frontend.
2. Install Demucs separately for neural separation and confirm that its command is reachable from the application.
### First project

Use a copy of cleared material. [Source 1](https://github.com/bradacz/localiosoundapp/blob/main/README.md) [Source 2](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/src/audio.rs) [Source 3](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/app/src/lib/audio-engine.ts)

1. Import a short original multitrack mix and request stem separation. Confirm the backend before comparing results.
2. Solo a layer, listen for leakage and then check the recombined mix at matched level.
### Hardware & software

Setup requirements [Source 1](https://github.com/bradacz/localiosoundapp/blob/main/README.md) [Source 2](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/src/audio.rs) [Source 3](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/app/src/lib/audio-engine.ts) [Source 4](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/Cargo.toml)

- **Hardware:** No universal RAM, GPU or free disk minimum for separation was verified.
- **Software:** The publisher lists macOS, Windows and Linux. The optional neural path needs a separate Demucs CLI.
- **Platforms:** See the documented scope for macOS, Windows, Linux.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/bradacz/localiosoundapp/blob/main/LICENSE) [Source 2](https://github.com/bradacz/localiosoundapp/blob/main/README.md) [Source 3](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/src/audio.rs) [Source 4](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/app/src/lib/audio-engine.ts) [Source 5](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/Cargo.toml)

- **Code:** MIT
- **Weights:** Check Demucs model terms and source recording permissions separately. The optional cloud services can incur additional charges.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A successful export can come from the fallback. Record the processing route before drawing conclusions about separation quality. [Source 1](https://github.com/bradacz/localiosoundapp/blob/main/README.md) [Source 2](https://github.com/bradacz/localiosoundapp/commit/ea8dc28726bf536083727cff5d2d9d0657024652)

### Limitations

A successful export can come from the fallback. Record the processing route before drawing conclusions about separation quality. [Source 1](https://github.com/bradacz/localiosoundapp/blob/main/README.md) [Source 2](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/src/audio.rs) [Source 3](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/app/src/lib/audio-engine.ts) [Source 4](https://github.com/bradacz/localiosoundapp/blob/ea8dc28726bf536083727cff5d2d9d0657024652/src-tauri/Cargo.toml)

### Get the tool

- [Repository](https://github.com/bradacz/localiosoundapp)
- [Documentation](https://github.com/bradacz/localiosoundapp/blob/main/README.md)

## NeRF from Scratch

3D, reconstruction & assets · Photogrammetry, scanning & neural rendering · Creative learning & authoring

First detailed guide in this library.

### Quality assessment: Quality unverified

Success with synthetic views does not establish performance on handheld footage with uncertain camera poses.

Scope: Teach how view synthesis differs from simply blending two photographs.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/LICENSE)
- **Creative results · documented:** The publisher compares renderings with a ray-traced reference on a synthetic test scene. [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/nerf/render.py) [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/train.py) [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/requirements.txt)
- **Reproducible setup · documented:** Python, PyTorch and the supplied training and rendering scripts. Confirm the compatible accelerator build separately. Reproduction unconfirmed. [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/requirements.txt)
- **Maintenance and support · documented:** Revision dated 2026-12-25. Ongoing support is unconfirmed. [Source](https://github.com/Ajaykola7/nerf-from-scratch/commit/c746153195e44139ae204417e4aded54c4bd7797)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Local training requires compute. Separately check rights in any replacement data or pretrained assets. [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/nerf/render.py) [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/train.py) [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/requirements.txt)

Success with synthetic views does not establish performance on handheld footage with uncertain camera poses. Source review only. We did not install or run it.

### How it uses AI

A PyTorch implementation learns a radiance field from synthetic camera views and compares it with a multiresolution hash-grid representation. [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/nerf/render.py) [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/train.py) [Source](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/requirements.txt)

### Introduction

A PyTorch implementation learns a radiance field from synthetic camera views and compares it with a multiresolution hash-grid representation. [Source 1](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source 2](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/nerf/render.py) [Source 3](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/train.py) [Source 4](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/requirements.txt)

### What it is good for

Teach how view synthesis differs from simply blending two photographs. [Source 1](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source 2](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/nerf/render.py) [Source 3](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/train.py) [Source 4](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/requirements.txt)

### Demo & examples

Suggested exercise, untested. Compare a thin edge in a view used for training and a neighboring view omitted from training. [Source 1](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source 2](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/nerf/render.py) [Source 3](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/train.py) [Source 4](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/requirements.txt)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source 2](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/nerf/render.py) [Source 3](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/train.py) [Source 4](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/requirements.txt)

1. Prepare Python 3.9 or later and the repository requirements.
2. Use the included ray tracer to generate the example views. The demonstration requires no external scene dataset.
### First project

Use a copy of cleared material. [Source 1](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source 2](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/nerf/render.py) [Source 3](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/train.py)

1. Use the documented train.py hash run, then compare with the NeRF configuration on the same generated scene.
2. Inspect a held-out view and compare geometry against the ray-traced reference.
### Hardware & software

Setup requirements [Source 1](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source 2](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/nerf/render.py) [Source 3](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/train.py) [Source 4](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/requirements.txt)

- **Hardware:** The author reports measurements for a specific test scene. They do not set a general memory, GPU or disk minimum.
- **Software:** Python, PyTorch and the supplied training and rendering scripts. Confirm the compatible accelerator build separately.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/LICENSE) [Source 2](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source 3](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/nerf/render.py) [Source 4](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/train.py) [Source 5](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/requirements.txt)

- **Code:** MIT
- **Weights:** Local training requires compute. Separately check rights in any replacement data or pretrained assets.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Total cost is unknown. Budget for hardware, hosting and rights.

### Why it merits attention

Success with synthetic views does not establish performance on handheld footage with uncertain camera poses. [Source 1](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source 2](https://github.com/Ajaykola7/nerf-from-scratch/commit/c746153195e44139ae204417e4aded54c4bd7797)

### Limitations

Success with synthetic views does not establish performance on handheld footage with uncertain camera poses. [Source 1](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md) [Source 2](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/nerf/render.py) [Source 3](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/train.py) [Source 4](https://github.com/Ajaykola7/nerf-from-scratch/blob/c746153195e44139ae204417e4aded54c4bd7797/requirements.txt)

### Get the tool

- [Repository](https://github.com/Ajaykola7/nerf-from-scratch)
- [Documentation](https://github.com/Ajaykola7/nerf-from-scratch/blob/main/README.md)

## Lyricly

Synchronizing song lyrics for karaoke and captions · Motion capture & character animation · Audio, music & voice

First detailed guide in this library.

### Quality assessment: Quality unverified

Repeated words and breath sounds can shift later timings. Inspect the final line as carefully as the first.

Scope: Set word cues for an original spoken or sung performance you control.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Compared the complete GPL-3.0 text with the publisher reference, including redistribution, source, modification and disclaimer provisions. [Source](https://github.com/hidden-space-xyz/Lyricly/blob/master/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md)
- **Reproducible setup · documented:** FFmpeg on the executable path, CUDA PyTorch and the optional Demucs and faster-whisper packages. Reproduction unconfirmed. [Source](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/pyproject.toml)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/hidden-space-xyz/Lyricly/commit/8309e95b8b80efc735dd5b9c95a85df2de94a84e)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The rendering code, separation weights and speech models have distinct terms. Secure text and performance rights. Budget for GPU time. [Source](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/analysis/transcription.py) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/rig.py) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/pyproject.toml) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/sky.py) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/core.py) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/lens.py)

Repeated words and breath sounds can shift later timings. Inspect the final line as carefully as the first. Source review only. We did not install or run it.

### How it uses AI

Demucs isolates a vocal track and faster-whisper estimates word positions for alignment with supplied text. The renderer uses those timings to animate type. [Source](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/analysis/transcription.py) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/rig.py) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/pyproject.toml) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/sky.py) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/core.py) [Source](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/lens.py)

### Introduction

Demucs isolates a vocal track and faster-whisper estimates word positions for alignment with supplied text. The renderer uses those timings to animate type. [Source 1](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md) [Source 2](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/analysis/transcription.py) [Source 3](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/rig.py) [Source 4](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/pyproject.toml) [Source 5](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/sky.py) [Source 6](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/core.py) [Source 7](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/lens.py)

### What it is good for

Set word cues for an original spoken or sung performance you control. [Source 1](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md) [Source 2](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/analysis/transcription.py) [Source 3](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/rig.py) [Source 4](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/pyproject.toml) [Source 5](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/sky.py) [Source 6](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/core.py) [Source 7](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/lens.py)

### Demo & examples

Suggested exercise, untested. Use two original lines with the same opening word. Check whether the animation follows the right occurrence. [Source 1](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md) [Source 2](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/analysis/transcription.py) [Source 3](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/rig.py) [Source 4](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/pyproject.toml) [Source 5](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/sky.py) [Source 6](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/core.py) [Source 7](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/lens.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md) [Source 2](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/analysis/transcription.py) [Source 3](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/rig.py) [Source 4](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/pyproject.toml) [Source 5](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/sky.py) [Source 6](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/core.py) [Source 7](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/lens.py)

1. Prepare Python 3.11 or newer, FFmpeg and the publisher’s CUDA build of PyTorch.
2. Install the analysis extra for separation and alignment. Check model downloads before starting a full project.
### First project

Use a copy of cleared material. [Source 1](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md) [Source 2](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/analysis/transcription.py) [Source 3](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/rig.py) [Source 4](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/sky.py) [Source 5](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/core.py) [Source 6](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/lens.py)

1. Use an original recording and your own text in a working project. Inspect word timings before rendering.
2. Preview the animation and correct repeated words or an early cue. Use the existing timing file when rerendering the same project.
### Hardware & software

Setup requirements [Source 1](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md) [Source 2](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/analysis/transcription.py) [Source 3](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/rig.py) [Source 4](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/pyproject.toml) [Source 5](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/sky.py) [Source 6](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/core.py) [Source 7](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/lens.py)

- **Hardware:** The publisher specifies an NVIDIA RTX 40 series or later and several GB of model downloads. RAM and VRAM minima remain unknown.
- **Software:** FFmpeg on the executable path, CUDA PyTorch and the optional Demucs and faster-whisper packages.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/hidden-space-xyz/Lyricly/blob/master/LICENSE) [Source 2](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md) [Source 3](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/analysis/transcription.py) [Source 4](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/rig.py) [Source 5](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/pyproject.toml) [Source 6](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/sky.py) [Source 7](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/core.py) [Source 8](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/lens.py)

- **Code:** GPL-3.0
- **Weights:** The rendering code, separation weights and speech models have distinct terms. Secure text and performance rights. Budget for GPU time.
- **Commercial:** Check copyleft and corresponding source obligations when distributing the software or modified builds. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

Repeated words and breath sounds can shift later timings. Inspect the final line as carefully as the first. [Source 1](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md) [Source 2](https://github.com/hidden-space-xyz/Lyricly/commit/8309e95b8b80efc735dd5b9c95a85df2de94a84e)

### Limitations

Repeated words and breath sounds can shift later timings. Inspect the final line as carefully as the first. [Source 1](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md) [Source 2](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/analysis/transcription.py) [Source 3](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/rig.py) [Source 4](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/pyproject.toml) [Source 5](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/sky.py) [Source 6](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/core.py) [Source 7](https://github.com/hidden-space-xyz/Lyricly/blob/8309e95b8b80efc735dd5b9c95a85df2de94a84e/src/lyricly/render/lens.py)

### Get the tool

- [Repository](https://github.com/hidden-space-xyz/Lyricly)
- [Documentation](https://github.com/hidden-space-xyz/Lyricly/blob/master/README.md)

## MIRROR and GAZE-TEXT

Physical, robotic & kinetic installations · Interactive, immersive & live media · Spatial audio & volumetric media

First detailed guide in this library.

### Quality assessment: Quality unverified

A headless preview cannot establish tracking latency or alignment in a physical pyramid. Check retention settings before use in public.

Scope: Plan an interactive portrait projection while separating camera tracking from the display geometry.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/matchcase/mirror/blob/main/LICENSE) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/assets/LICENSE-APACHE-2.0)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/matchcase/mirror/blob/main/README.md)
- **Reproducible setup · documented:** Python, PyTorch, MediaPipe and ModernGL. The physical display is a separate part of the installation. Reproduction unconfirmed. [Source](https://github.com/matchcase/mirror/blob/main/README.md) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/pyproject.toml)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/matchcase/mirror/commit/2dca199d76f5cdddff643af2eb52b72c7597943d)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The MIT code and the included Apache notice have separate scopes. Check the mesh, tracking assets, trained weights, participant consent and display costs. [Source](https://github.com/matchcase/mirror/blob/main/README.md) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_preview.py) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/assets/LICENSE-APACHE-2.0) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/model.py) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/pyproject.toml) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_gaze_preview.py) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/renderer/hud.py) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/engine.py)

A headless preview cannot establish tracking latency or alignment in a physical pyramid. Check retention settings before use in public. Source review only. We did not install or run it.

### How it uses AI

MIRROR anchors a field of surface Gaussians to a MediaPipe face mesh for a floating portrait. GAZE-TEXT uses a separate model for a reading installation. [Source](https://github.com/matchcase/mirror/blob/main/README.md) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_preview.py) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/model.py) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/pyproject.toml) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_gaze_preview.py) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/renderer/hud.py) [Source](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/engine.py)

### Introduction

MIRROR anchors a field of surface Gaussians to a MediaPipe face mesh for a floating portrait. GAZE-TEXT uses a separate model for a reading installation. [Source 1](https://github.com/matchcase/mirror/blob/main/README.md) [Source 2](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_preview.py) [Source 3](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/model.py) [Source 4](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/pyproject.toml) [Source 5](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_gaze_preview.py) [Source 6](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/renderer/hud.py) [Source 7](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/engine.py)

### What it is good for

Plan an interactive portrait projection while separating camera tracking from the display geometry. [Source 1](https://github.com/matchcase/mirror/blob/main/README.md) [Source 2](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_preview.py) [Source 3](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/model.py) [Source 4](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/pyproject.toml) [Source 5](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_gaze_preview.py) [Source 6](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/renderer/hud.py) [Source 7](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/engine.py)

### Demo & examples

Suggested exercise, untested. Compare the four views of a synthetic portrait for clipping and alignment before connecting a camera. [Source 1](https://github.com/matchcase/mirror/blob/main/README.md) [Source 2](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_preview.py) [Source 3](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/model.py) [Source 4](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/pyproject.toml) [Source 5](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_gaze_preview.py) [Source 6](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/renderer/hud.py) [Source 7](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/engine.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/matchcase/mirror/blob/main/README.md) [Source 2](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_preview.py) [Source 3](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/model.py) [Source 4](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/pyproject.toml) [Source 5](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_gaze_preview.py) [Source 6](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/renderer/hud.py) [Source 7](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/engine.py)

1. Set up Python 3.11 or 3.12. For GPU work choose the appropriate PyTorch build before the project’s editable installation.
2. Use the publisher’s preview script first. Verify the required fixed weights and model files before bringing a camera into the room.
### First project

Use a copy of cleared material. [Source 1](https://github.com/matchcase/mirror/blob/main/README.md) [Source 2](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_preview.py) [Source 3](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/model.py) [Source 4](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_gaze_preview.py) [Source 5](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/renderer/hud.py) [Source 6](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/engine.py)

1. Render a no-camera preview and inspect the output from the intended viewing angle.
2. Test the four-sided Pepper’s Ghost layout with a consenting participant only after reviewing the camera and gallery memory settings.
### Hardware & software

Setup requirements [Source 1](https://github.com/matchcase/mirror/blob/main/README.md) [Source 2](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_preview.py) [Source 3](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/model.py) [Source 4](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/pyproject.toml) [Source 5](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_gaze_preview.py) [Source 6](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/renderer/hud.py) [Source 7](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/engine.py)

- **Hardware:** CUDA driver compatibility matters on the GPU route. The complete memory and disk requirement for a live gallery remains unknown.
- **Software:** Python, PyTorch, MediaPipe and ModernGL. The physical display is a separate part of the installation.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/matchcase/mirror/blob/main/LICENSE) [Source 2](https://github.com/matchcase/mirror/blob/main/README.md) [Source 3](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_preview.py) [Source 4](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/assets/LICENSE-APACHE-2.0) [Source 5](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/model.py) [Source 6](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/pyproject.toml) [Source 7](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_gaze_preview.py) [Source 8](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/renderer/hud.py) [Source 9](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/engine.py)

- **Code:** MIT
- **Weights:** The MIT code and the included Apache notice have separate scopes. Check the mesh, tracking assets, trained weights, participant consent and display costs.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Total cost is unknown. Budget for hardware, hosting and rights.

### Why it merits attention

A headless preview cannot establish tracking latency or alignment in a physical pyramid. Check retention settings before use in public. [Source 1](https://github.com/matchcase/mirror/blob/main/README.md) [Source 2](https://github.com/matchcase/mirror/commit/2dca199d76f5cdddff643af2eb52b72c7597943d)

### Limitations

A headless preview cannot establish tracking latency or alignment in a physical pyramid. Check retention settings before use in public. [Source 1](https://github.com/matchcase/mirror/blob/main/README.md) [Source 2](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_preview.py) [Source 3](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/model.py) [Source 4](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/pyproject.toml) [Source 5](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/scripts/render_gaze_preview.py) [Source 6](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/renderer/hud.py) [Source 7](https://github.com/matchcase/mirror/blob/2dca199d76f5cdddff643af2eb52b72c7597943d/src/mirror/diffusion/engine.py)

### Get the tool

- [Repository](https://github.com/matchcase/mirror)
- [Documentation](https://github.com/matchcase/mirror/blob/main/README.md)

## TranscribeLab

Audio, music & voice · Accessible media & assistive creation · Multilingual narration and editable localization

First detailed guide in this library.

### Quality assessment: Quality unverified

A smaller speech model may miss names or regional vocabulary. Check doubtful passages with the speaker’s permission.

Scope: Transcribe an interview on a CPU-only workstation and prepare subtitles for correction.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/mabbosch/TranscribeLab/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/mabbosch/TranscribeLab/blob/main/README.md)
- **Reproducible setup · documented:** The reference setup is Ubuntu with Python, FFmpeg, CTranslate2 and faster-whisper. Reproduction unconfirmed. [Source](https://github.com/mabbosch/TranscribeLab/blob/main/README.md) [Source](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/requirements.txt)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/mabbosch/TranscribeLab/releases/tag/v1.0.0) [Source](https://github.com/mabbosch/TranscribeLab/commit/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The MIT application, speech checkpoints and codec builds have separate terms. Model storage and local computation remain your responsibility. [Source](https://github.com/mabbosch/TranscribeLab/blob/main/README.md) [Source](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/app.py) [Source](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/motor.py) [Source](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/requirements.txt)

A smaller speech model may miss names or regional vocabulary. Check doubtful passages with the speaker’s permission. Source review only. We did not install or run it.

### How it uses AI

The desktop app uses faster-whisper and CTranslate2 for local speech recognition and can produce timed subtitles or plain text. [Source](https://github.com/mabbosch/TranscribeLab/blob/main/README.md) [Source](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/app.py) [Source](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/motor.py) [Source](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/requirements.txt)

### Introduction

The desktop app uses faster-whisper and CTranslate2 for local speech recognition and can produce timed subtitles or plain text. [Source 1](https://github.com/mabbosch/TranscribeLab/blob/main/README.md) [Source 2](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/app.py) [Source 3](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/motor.py) [Source 4](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/requirements.txt)

### What it is good for

Transcribe an interview on a CPU-only workstation and prepare subtitles for correction. [Source 1](https://github.com/mabbosch/TranscribeLab/blob/main/README.md) [Source 2](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/app.py) [Source 3](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/motor.py) [Source 4](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/requirements.txt)

### Demo & examples

Suggested exercise, untested. Compare the tiny and small models on the same sentence containing two names. [Source 1](https://github.com/mabbosch/TranscribeLab/blob/main/README.md) [Source 2](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/app.py) [Source 3](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/motor.py) [Source 4](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/requirements.txt)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/mabbosch/TranscribeLab/blob/main/README.md) [Source 2](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/app.py) [Source 3](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/motor.py) [Source 4](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/requirements.txt)

1. The publisher uses Ubuntu 24.04 LTS and Python 3.12. Inspect the documented installation script and requirements first.
2. Prepare FFmpeg and the Python dependencies. Select a model size appropriate to the machine before loading a long recording.
### First project

Use a copy of cleared material. [Source 1](https://github.com/mabbosch/TranscribeLab/blob/main/README.md) [Source 2](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/app.py) [Source 3](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/motor.py)

1. Open a short audio or video file in the desktop interface and generate a transcript.
2. Export TXT for copy editing and SRT for a timing pass. Check the two files against the recording.
### Hardware & software

Setup requirements [Source 1](https://github.com/mabbosch/TranscribeLab/blob/main/README.md) [Source 2](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/app.py) [Source 3](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/motor.py) [Source 4](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/requirements.txt)

- **Hardware:** The publisher recommends 8 GB RAM or more depending on model and duration. A dedicated GPU is unnecessary for the documented CPU path. Disk minima are unknown.
- **Software:** The reference setup is Ubuntu with Python, FFmpeg, CTranslate2 and faster-whisper.
- **Platforms:** See the documented scope for Linux.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/mabbosch/TranscribeLab/blob/main/LICENSE) [Source 2](https://github.com/mabbosch/TranscribeLab/blob/main/README.md) [Source 3](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/app.py) [Source 4](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/motor.py) [Source 5](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/requirements.txt)

- **Code:** MIT
- **Weights:** The MIT application, speech checkpoints and codec builds have separate terms. Model storage and local computation remain your responsibility.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A smaller speech model may miss names or regional vocabulary. Check doubtful passages with the speaker’s permission. [Source 1](https://github.com/mabbosch/TranscribeLab/blob/main/README.md) [Source 2](https://github.com/mabbosch/TranscribeLab/releases/tag/v1.0.0) [Source 3](https://github.com/mabbosch/TranscribeLab/commit/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad)

### Limitations

A smaller speech model may miss names or regional vocabulary. Check doubtful passages with the speaker’s permission. [Source 1](https://github.com/mabbosch/TranscribeLab/blob/main/README.md) [Source 2](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/app.py) [Source 3](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/motor.py) [Source 4](https://github.com/mabbosch/TranscribeLab/blob/703edadd7eedf1e57078dafbb73ecb13fd6fd2ad/requirements.txt)

### Get the tool

- [Repository](https://github.com/mabbosch/TranscribeLab)
- [Documentation](https://github.com/mabbosch/TranscribeLab/blob/main/README.md)

## Moving Shapes Video Diffusion

Creative learning & authoring · Motion capture & character animation · Computational art & creative coding

First detailed guide in this library.

### Quality assessment: Quality unverified

The model targets simple synthetic shapes. It has no documented natural-language or photoreal scene workflow.

Scope: Demonstrate how a class label influences a short animation while holding the training data generator fixed.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md)
- **Reproducible setup · documented:** Python and the repository’s training packages. The sampler consumes a checkpoint and class label. Reproduction unconfirmed. [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/pyproject.toml)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/commit/327970ad03344e5738493080216a78370c091880)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Synthetic examples avoid a third-party weight download. Compute and any real replacement footage require separate budgeting and permissions. [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/model.py) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/data.py) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/pyproject.toml) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/flow.py) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/train.py) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/sample.py)

The model targets simple synthetic shapes. It has no documented natural-language or photoreal scene workflow. Source review only. We did not install or run it.

### How it uses AI

A class-conditioned video diffusion model learns motion from synthetic moving shapes generated during training. [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/model.py) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/data.py) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/pyproject.toml) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/flow.py) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/train.py) [Source](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/sample.py)

### Introduction

A class-conditioned video diffusion model learns motion from synthetic moving shapes generated during training. [Source 1](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md) [Source 2](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/model.py) [Source 3](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/data.py) [Source 4](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/pyproject.toml) [Source 5](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/flow.py) [Source 6](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/train.py) [Source 7](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/sample.py)

### What it is good for

Demonstrate how a class label influences a short animation while holding the training data generator fixed. [Source 1](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md) [Source 2](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/model.py) [Source 3](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/data.py) [Source 4](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/pyproject.toml) [Source 5](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/flow.py) [Source 6](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/train.py) [Source 7](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/sample.py)

### Demo & examples

Suggested exercise, untested. Sample the same class twice and compare where the contour changes midway through the clip. [Source 1](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md) [Source 2](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/model.py) [Source 3](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/data.py) [Source 4](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/pyproject.toml) [Source 5](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/flow.py) [Source 6](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/train.py) [Source 7](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/sample.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md) [Source 2](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/model.py) [Source 3](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/data.py) [Source 4](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/pyproject.toml) [Source 5](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/flow.py) [Source 6](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/train.py) [Source 7](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/sample.py)

1. Prepare an isolated Python environment and follow the editable installation with the dev extra.
2. Review the synthetic data generator and choose a documented training preset. There is no pretrained checkpoint in the repository.
### First project

Use a copy of cleared material. [Source 1](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md) [Source 2](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/model.py) [Source 3](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/data.py) [Source 4](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/flow.py) [Source 5](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/train.py) [Source 6](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/sample.py)

1. Use the osvideo training module to save a checkpoint. Monitor training before allocating a longer run.
2. Use the sampling module to request a circle and save a frame sheet and a short GIF. Check the first and last frame for shape consistency.
### Hardware & software

Setup requirements [Source 1](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md) [Source 2](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/model.py) [Source 3](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/data.py) [Source 4](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/pyproject.toml) [Source 5](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/flow.py) [Source 6](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/train.py) [Source 7](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/sample.py)

- **Hardware:** The publisher’s tiny configuration uses eight frames at 32 by 32 and can run slowly on CPU. GPU needs and storage vary with the preset.
- **Software:** Python and the repository’s training packages. The sampler consumes a checkpoint and class label.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/LICENSE) [Source 2](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md) [Source 3](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/model.py) [Source 4](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/data.py) [Source 5](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/pyproject.toml) [Source 6](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/flow.py) [Source 7](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/train.py) [Source 8](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/sample.py)

- **Code:** MIT
- **Weights:** Synthetic examples avoid a third-party weight download. Compute and any real replacement footage require separate budgeting and permissions.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Total cost is unknown. Budget for hardware, hosting and rights.

### Why it merits attention

The model targets simple synthetic shapes. It has no documented natural-language or photoreal scene workflow. [Source 1](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md) [Source 2](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/commit/327970ad03344e5738493080216a78370c091880)

### Limitations

The model targets simple synthetic shapes. It has no documented natural-language or photoreal scene workflow. [Source 1](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md) [Source 2](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/model.py) [Source 3](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/data.py) [Source 4](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/pyproject.toml) [Source 5](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/flow.py) [Source 6](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/train.py) [Source 7](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/327970ad03344e5738493080216a78370c091880/osvideo/sample.py)

### Get the tool

- [Repository](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai)
- [Documentation](https://github.com/jamesembeddedsystems02-star/open-source-video-gen-ai/blob/main/README.md)

## Multimodal NLE

Editing, captions & post-production · Video, animation & film

First detailed guide in this library.

### Quality assessment: Quality unverified

The publisher lists word-level karaoke subtitles as unfinished. Review ordinary subtitles and edit operations separately.

Scope: Assemble a rough cut from interview lines and matching action shots while retaining control over changes.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Javier-Larry/multimodal-nle/blob/main/LICENSE) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/THIRD_PARTY_NOTICES.md)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md)
- **Reproducible setup · documented:** The tested configuration is Apple Silicon with macOS 14 or newer. Semantic analysis uses Python services. Reproduction unconfirmed. [Source](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/semantic/src/semantic/models.py) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/AudioPage.swift) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/RenderJob.swift) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/agent/src/agent_service/providers.py)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/Javier-Larry/multimodal-nle/releases/tag/v0.1.0-preview.0) [Source](https://github.com/Javier-Larry/multimodal-nle/commit/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Local search and DeepSeek planning are separate. Check the model terms, API costs and any information shared with the service. [Source](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/semantic/src/semantic/models.py) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/THIRD_PARTY_NOTICES.md) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/AudioPage.swift) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/RenderJob.swift) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/agent/src/agent_service/providers.py)

The publisher lists word-level karaoke subtitles as unfinished. Review ordinary subtitles and edit operations separately. Source review only. We did not install or run it.

### How it uses AI

Whisper and Chinese CLIP provide local speech and image search. DeepSeek proposes structured editing operations for a human to review before applying them. [Source](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/semantic/src/semantic/models.py) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/AudioPage.swift) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/RenderJob.swift) [Source](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/agent/src/agent_service/providers.py)

### Introduction

Whisper and Chinese CLIP provide local speech and image search. DeepSeek proposes structured editing operations for a human to review before applying them. [Source 1](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md) [Source 2](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/semantic/src/semantic/models.py) [Source 3](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/AudioPage.swift) [Source 4](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/RenderJob.swift) [Source 5](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/agent/src/agent_service/providers.py)

### What it is good for

Assemble a rough cut from interview lines and matching action shots while retaining control over changes. [Source 1](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md) [Source 2](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/semantic/src/semantic/models.py) [Source 3](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/AudioPage.swift) [Source 4](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/RenderJob.swift) [Source 5](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/agent/src/agent_service/providers.py)

### Demo & examples

Suggested exercise, untested. Find a line of dialogue that mentions a bicycle, then check whether the selected shot actually shows it. [Source 1](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md) [Source 2](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/semantic/src/semantic/models.py) [Source 3](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/AudioPage.swift) [Source 4](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/RenderJob.swift) [Source 5](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/agent/src/agent_service/providers.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md) [Source 2](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/semantic/src/semantic/models.py) [Source 3](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/AudioPage.swift) [Source 4](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/RenderJob.swift) [Source 5](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/agent/src/agent_service/providers.py)

1. Use the published macOS build setup with Xcode 16, Swift 6, xcodegen, uv and swiftlint.
2. Generate the Xcode project following the publisher’s source instructions. Prepare the Python services and obtain the local search weights.
### First project

Use a copy of cleared material. [Source 1](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md) [Source 2](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/semantic/src/semantic/models.py) [Source 3](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/AudioPage.swift) [Source 4](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/RenderJob.swift) [Source 5](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/agent/src/agent_service/providers.py)

1. Index a cleared short project. Compare a search for spoken words with one for a visible object.
2. Review the proposed edit and its differences from the timeline, then apply a single change on a copy. Inspect the new cut before accepting another.
### Hardware & software

Setup requirements [Source 1](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md) [Source 2](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/semantic/src/semantic/models.py) [Source 3](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/AudioPage.swift) [Source 4](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/RenderJob.swift) [Source 5](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/agent/src/agent_service/providers.py)

- **Hardware:** Allow space for Whisper small, Chinese CLIP and the source media. Complete RAM and disk minima are undocumented.
- **Software:** The tested configuration is Apple Silicon with macOS 14 or newer. Semantic analysis uses Python services.
- **Platforms:** See the documented scope for macOS.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/Javier-Larry/multimodal-nle/blob/main/LICENSE) [Source 2](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md) [Source 3](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/semantic/src/semantic/models.py) [Source 4](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/THIRD_PARTY_NOTICES.md) [Source 5](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/AudioPage.swift) [Source 6](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/RenderJob.swift) [Source 7](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/agent/src/agent_service/providers.py)

- **Code:** MIT
- **Weights:** Local search and DeepSeek planning are separate. Check the model terms, API costs and any information shared with the service.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

The publisher lists word-level karaoke subtitles as unfinished. Review ordinary subtitles and edit operations separately. [Source 1](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md) [Source 2](https://github.com/Javier-Larry/multimodal-nle/releases/tag/v0.1.0-preview.0) [Source 3](https://github.com/Javier-Larry/multimodal-nle/commit/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2)

### Limitations

The publisher lists word-level karaoke subtitles as unfinished. Review ordinary subtitles and edit operations separately. [Source 1](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md) [Source 2](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/semantic/src/semantic/models.py) [Source 3](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/AudioPage.swift) [Source 4](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/packages/AppUI/Sources/AppUI/RenderJob.swift) [Source 5](https://github.com/Javier-Larry/multimodal-nle/blob/8eca3b79c14f6cd5fac78eb4340699f4df65b4c2/services/agent/src/agent_service/providers.py)

### Get the tool

- [Repository](https://github.com/Javier-Larry/multimodal-nle)
- [Documentation](https://github.com/Javier-Larry/multimodal-nle/blob/main/README.md)

## Hearwood

Nature recording and soundscape annotation · Interactive, immersive & live media · Data art & scientific visualization · Browser tools & web media

First detailed guide in this library.

### Quality assessment: Quality unverified

The model covers the Amazon basin. It may miss calls elsewhere or assign them to an Amazonian species.

Scope: Build a listening station that lets visitors trace a visual event back to a field recording.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/LICENSE)
- **Creative results · documented:** The publisher offers an interactive dawn recording. The display links a detection to the excerpt that triggered it. No independent species check was established. [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/scene/Air.tsx) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/index.html) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/package.json) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/worker/listen.worker.ts) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/App.tsx) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/lib/calls.ts) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/analyse.html) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/main.tsx)
- **Reproducible setup · documented:** The browser uses ONNX Runtime Web in a worker, with WebGPU or a WebAssembly fallback. The local development route uses npm. No operating system requirement is stated. Reproduction unconfirmed. [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/package.json)
- **Maintenance and support · documented:** Revision dated 2026-12-25. Ongoing support is unconfirmed. [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/commit/d657b3a03c9cd0c8082fd3287c95b066330b0f6b)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Check Google Perch model and recording rights separately. The Meta API field report receives names, counts and timings according to the author. Confirm access and charges before using that feature. [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/scene/Air.tsx) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/index.html) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/package.json) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/worker/listen.worker.ts) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/App.tsx) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/lib/calls.ts) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/analyse.html) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/main.tsx)

The model covers the Amazon basin. It may miss calls elsewhere or assign them to an Amazonian species. Source review only. We did not install or run it.

### How it uses AI

Perch v2 identifies calls in five-second windows of 32 kHz audio. Trees and animals appear in a virtual valley in time with the detections. [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/scene/Air.tsx) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/index.html) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/package.json) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/worker/listen.worker.ts) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/App.tsx) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/lib/calls.ts) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/analyse.html) [Source](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/main.tsx)

### Introduction

Perch v2 identifies calls in five-second windows of 32 kHz audio. Trees and animals appear in a virtual valley in time with the detections. [Source 1](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source 2](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/scene/Air.tsx) [Source 3](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/index.html) [Source 4](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/package.json) [Source 5](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/worker/listen.worker.ts) [Source 6](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/App.tsx) [Source 7](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/lib/calls.ts) [Source 8](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/analyse.html) [Source 9](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/main.tsx)

### What it is good for

Build a listening station that lets visitors trace a visual event back to a field recording. [Source 1](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source 2](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/scene/Air.tsx) [Source 3](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/index.html) [Source 4](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/package.json) [Source 5](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/worker/listen.worker.ts) [Source 6](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/App.tsx) [Source 7](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/lib/calls.ts) [Source 8](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/analyse.html) [Source 9](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/main.tsx)

### Demo & examples

Suggested exercise, untested. Choose two overlapping calls and compare the display with the underlying audio before writing a wall label. [Source 1](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source 2](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/scene/Air.tsx) [Source 3](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/index.html) [Source 4](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/package.json) [Source 5](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/worker/listen.worker.ts) [Source 6](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/App.tsx) [Source 7](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/lib/calls.ts) [Source 8](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/analyse.html) [Source 9](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/main.tsx)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source 2](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/scene/Air.tsx) [Source 3](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/index.html) [Source 4](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/package.json) [Source 5](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/worker/listen.worker.ts) [Source 6](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/App.tsx) [Source 7](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/lib/calls.ts) [Source 8](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/analyse.html) [Source 9](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/main.tsx)

1. Try the publisher's browser demo without an account.
2. For a local copy use npm ci followed by npm run dev in the project folder.
### First project

Use a copy of cleared material. [Source 1](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source 2](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/scene/Air.tsx) [Source 3](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/index.html) [Source 4](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/worker/listen.worker.ts) [Source 5](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/App.tsx) [Source 6](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/lib/calls.ts) [Source 7](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/analyse.html) [Source 8](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/main.tsx)

1. Select Play an Amazon dawn and listen for overlapping calls.
2. Click an animal to hear its five-second excerpt and inspect the confidence score.
### Hardware & software

Setup requirements [Source 1](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source 2](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/scene/Air.tsx) [Source 3](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/index.html) [Source 4](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/package.json) [Source 5](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/worker/listen.worker.ts) [Source 6](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/App.tsx) [Source 7](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/lib/calls.ts) [Source 8](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/analyse.html) [Source 9](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/main.tsx)

- **Hardware:** The Amazon model download is about 133 MB and is cached by the browser. No minimum RAM or VRAM is specified.
- **Software:** The browser uses ONNX Runtime Web in a worker, with WebGPU or a WebAssembly fallback. The local development route uses npm. No operating system requirement is stated.
- **Platforms:** See the documented scope for Browser.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/LICENSE) [Source 2](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source 3](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/scene/Air.tsx) [Source 4](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/index.html) [Source 5](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/package.json) [Source 6](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/worker/listen.worker.ts) [Source 7](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/App.tsx) [Source 8](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/lib/calls.ts) [Source 9](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/analyse.html) [Source 10](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/main.tsx)

- **Code:** MIT
- **Weights:** Check Google Perch model and recording rights separately. The Meta API field report receives names, counts and timings according to the author. Confirm access and charges before using that feature.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

The model covers the Amazon basin. It may miss calls elsewhere or assign them to an Amazonian species. [Source 1](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source 2](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/commit/d657b3a03c9cd0c8082fd3287c95b066330b0f6b)

### Limitations

The model covers the Amazon basin. It may miss calls elsewhere or assign them to an Amazonian species. [Source 1](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md) [Source 2](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/scene/Air.tsx) [Source 3](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/index.html) [Source 4](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/package.json) [Source 5](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/worker/listen.worker.ts) [Source 6](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/App.tsx) [Source 7](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/lib/calls.ts) [Source 8](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/analyse.html) [Source 9](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/d657b3a03c9cd0c8082fd3287c95b066330b0f6b/src/main.tsx)

### Get the tool

- [Repository](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood)
- [Documentation](https://github.com/AIVIETNAM-AIO-felixdoit/hearwood/blob/main/README.md)

## Paper Cut Studio

Images & design · Motion capture & character animation · Browser tools & web media

First detailed guide in this library.

### Quality assessment: Quality unverified

A clean silhouette in a static preview may still show halos against a moving paper layer.

Scope: Make a moving paper invitation using a cutout of an object you photographed.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md)
- **Reproducible setup · documented:** The documented local web stack uses npm and a browser. The Python cutout option adds rembg and Pillow. Supported operating system versions are unspecified. Reproduction unconfirmed. [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/package.json)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/TejaPriyan/paper-cut-studio/commit/0d87090a08522419547f0d8ff91f419a676ae866)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Browser cutout is available without a login according to the project. Verify the model and bundled asset licenses separately before distribution. Local processing costs are unspecified. [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Video.tsx) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/index.html) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/package.json) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Root.tsx) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/index.ts) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/paper.tsx)

A clean silhouette in a static preview may still show halos against a moving paper layer. Source review only. We did not install or run it.

### How it uses AI

Browser ONNX inference removes a photo background before a tight crop places the subject in an animated paper collage. [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Video.tsx) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/index.html) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/package.json) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Root.tsx) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/index.ts) [Source](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/paper.tsx)

### Introduction

Browser ONNX inference removes a photo background before a tight crop places the subject in an animated paper collage. [Source 1](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md) [Source 2](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Video.tsx) [Source 3](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/index.html) [Source 4](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/package.json) [Source 5](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Root.tsx) [Source 6](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/index.ts) [Source 7](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/paper.tsx)

### What it is good for

Make a moving paper invitation using a cutout of an object you photographed. [Source 1](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md) [Source 2](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Video.tsx) [Source 3](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/index.html) [Source 4](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/package.json) [Source 5](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Root.tsx) [Source 6](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/index.ts) [Source 7](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/paper.tsx)

### Demo & examples

Suggested exercise, untested. Photograph a wire whisk against a plain wall. Inspect the spaces between wires over a bright background and a dark one. [Source 1](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md) [Source 2](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Video.tsx) [Source 3](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/index.html) [Source 4](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/package.json) [Source 5](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Root.tsx) [Source 6](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/index.ts) [Source 7](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/paper.tsx)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md) [Source 2](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Video.tsx) [Source 3](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/index.html) [Source 4](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/package.json) [Source 5](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Root.tsx) [Source 6](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/index.ts) [Source 7](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/paper.tsx)

1. In the source folder run npm install followed by npm run web:build.
2. Start the local server with npm run web and open the address it provides in a browser.
### First project

Use a copy of cleared material. [Source 1](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md) [Source 2](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Video.tsx) [Source 3](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/index.html) [Source 4](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Root.tsx) [Source 5](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/index.ts) [Source 6](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/paper.tsx)

1. Upload a photo, select AI Cutout and inspect the sticker edges in the live preview.
2. Choose a paper template and compare a square frame with the vertical layout before exporting a looping GIF.
### Hardware & software

Setup requirements [Source 1](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md) [Source 2](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Video.tsx) [Source 3](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/index.html) [Source 4](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/package.json) [Source 5](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Root.tsx) [Source 6](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/index.ts) [Source 7](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/paper.tsx)

- **Hardware:** The publisher gives no minimum memory, graphics or storage specification for the browser route.
- **Software:** The documented local web stack uses npm and a browser. The Python cutout option adds rembg and Pillow. Supported operating system versions are unspecified.
- **Platforms:** See the documented scope for Browser.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/TejaPriyan/paper-cut-studio/blob/main/LICENSE) [Source 2](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md) [Source 3](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Video.tsx) [Source 4](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/index.html) [Source 5](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/package.json) [Source 6](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Root.tsx) [Source 7](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/index.ts) [Source 8](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/paper.tsx)

- **Code:** MIT
- **Weights:** Browser cutout is available without a login according to the project. Verify the model and bundled asset licenses separately before distribution. Local processing costs are unspecified.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Total cost is unknown. Budget for hardware, hosting and rights.

### Why it merits attention

A clean silhouette in a static preview may still show halos against a moving paper layer. [Source 1](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md) [Source 2](https://github.com/TejaPriyan/paper-cut-studio/commit/0d87090a08522419547f0d8ff91f419a676ae866)

### Limitations

A clean silhouette in a static preview may still show halos against a moving paper layer. [Source 1](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md) [Source 2](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Video.tsx) [Source 3](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/index.html) [Source 4](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/package.json) [Source 5](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/Root.tsx) [Source 6](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/index.ts) [Source 7](https://github.com/TejaPriyan/paper-cut-studio/blob/0d87090a08522419547f0d8ff91f419a676ae866/src/paper.tsx)

### Get the tool

- [Repository](https://github.com/TejaPriyan/paper-cut-studio)
- [Documentation](https://github.com/TejaPriyan/paper-cut-studio/blob/main/README.md)

## Lumen

Machine-assisted discovery in cultural collections · Mobile, edge & on-device creation · Photography, restoration & color

First detailed guide in this library.

### Quality assessment: Experimental

The publisher describes this gallery as an early prerelease with rough edges while core features settle.

Scope: Find an untagged location photograph using the look of a storefront or a word on its sign.

Evidence checked: 2026-12-26. No local execution implied.

Why Experimental: The publisher describes this gallery as an early prerelease with rough edges while core features settle. https://github.com/jacky2060/Lumen/blob/main/README.md https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/ocr.rs https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/Cargo.toml https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/clip.rs https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-media/src/video.rs https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/ocr.rs https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/model_manager.rs

- **Open-source software license · verified:** Compared the complete GPL-3.0 text with the publisher reference, including redistribution, source, modification and disclaimer provisions. [Source](https://github.com/jacky2060/Lumen/blob/main/LICENSE) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/THIRD_PARTY_NOTICES.md)
- **Creative results · documented:** The desktop gallery documentation shows a semantic food search over public-domain and CC0 images. Accuracy on other collections is unknown. [Source](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/ocr.rs) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/Cargo.toml) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/clip.rs) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-media/src/video.rs) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/ocr.rs) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/model_manager.rs)
- **Reproducible setup · documented:** Linux x86_64 and Android 10 or later on arm64-v8a are documented for the release packages. The app uses Flutter, Rust and ONNX Runtime. Reproduction unconfirmed. [Source](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/Cargo.toml)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/jacky2060/Lumen/releases/tag/v0.2.6) [Source](https://github.com/jacky2060/Lumen/commit/30c9a8b1067793b4bcd32297bdd95683ddadb19a)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The gallery can operate without downloaded models. Semantic retrieval requires models with their own terms. The publisher describes local indexing without an account. Confirm model access and storage needs. [Source](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/THIRD_PARTY_NOTICES.md) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/ocr.rs) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/Cargo.toml) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/clip.rs) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-media/src/video.rs) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/ocr.rs) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/model_manager.rs)

The publisher describes this gallery as an early prerelease with rough edges while core features settle. Source review only. We did not install or run it.

### How it uses AI

On-device vision and language embeddings retrieve stills by description. OCR also searches for words visible inside a frame. [Source](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/ocr.rs) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/Cargo.toml) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/clip.rs) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-media/src/video.rs) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/ocr.rs) [Source](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/model_manager.rs)

### Introduction

On-device vision and language embeddings retrieve stills by description. OCR also searches for words visible inside a frame. [Source 1](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source 2](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh) [Source 3](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/ocr.rs) [Source 4](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/Cargo.toml) [Source 5](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/clip.rs) [Source 6](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-media/src/video.rs) [Source 7](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/ocr.rs) [Source 8](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/model_manager.rs)

### What it is good for

Find an untagged location photograph using the look of a storefront or a word on its sign. [Source 1](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source 2](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh) [Source 3](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/ocr.rs) [Source 4](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/Cargo.toml) [Source 5](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/clip.rs) [Source 6](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-media/src/video.rs) [Source 7](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/ocr.rs) [Source 8](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/model_manager.rs)

### Demo & examples

Suggested exercise, untested. Search for a striped awning and then a shop name. Compare missed frames and false matches before indexing the rest of a shoot. [Source 1](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source 2](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh) [Source 3](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/ocr.rs) [Source 4](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/Cargo.toml) [Source 5](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/clip.rs) [Source 6](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-media/src/video.rs) [Source 7](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/ocr.rs) [Source 8](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/model_manager.rs)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source 2](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh) [Source 3](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/ocr.rs) [Source 4](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/Cargo.toml) [Source 5](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/clip.rs) [Source 6](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-media/src/video.rs) [Source 7](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/ocr.rs) [Source 8](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/model_manager.rs)

1. For Linux download the x86_64 AppImage from Releases, enable execution and launch the file. Some systems require FUSE 2.
2. On Android use the matching release APK and grant folder access through the setup guide.
### First project

Use a copy of cleared material. [Source 1](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source 2](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh) [Source 3](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/ocr.rs) [Source 4](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/clip.rs) [Source 5](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-media/src/video.rs) [Source 6](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/ocr.rs) [Source 7](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/model_manager.rs)

1. Select a small working folder and add the AI models in setup or settings.
2. Compare a descriptive Smart Search with a search for lettering visible in a photograph.
### Hardware & software

Setup requirements [Source 1](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source 2](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh) [Source 3](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/ocr.rs) [Source 4](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/Cargo.toml) [Source 5](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/clip.rs) [Source 6](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-media/src/video.rs) [Source 7](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/ocr.rs) [Source 8](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/model_manager.rs)

- **Hardware:** Choose downloads to fit the device. An exact minimum RAM or VRAM requirement for this search is unconfirmed.
- **Software:** Linux x86_64 and Android 10 or later on arm64-v8a are documented for the release packages. The app uses Flutter, Rust and ONNX Runtime.
- **Platforms:** See the documented scope for Linux, Android.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/jacky2060/Lumen/blob/main/LICENSE) [Source 2](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source 3](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh) [Source 4](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/THIRD_PARTY_NOTICES.md) [Source 5](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/ocr.rs) [Source 6](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/Cargo.toml) [Source 7](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/clip.rs) [Source 8](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-media/src/video.rs) [Source 9](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/ocr.rs) [Source 10](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/model_manager.rs)

- **Code:** GPL-3.0
- **Weights:** The gallery can operate without downloaded models. Semantic retrieval requires models with their own terms. The publisher describes local indexing without an account. Confirm model access and storage needs.
- **Commercial:** Check copyleft and corresponding source obligations when distributing the software or modified builds. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

The publisher describes this gallery as an early prerelease with rough edges while core features settle. [Source 1](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source 2](https://github.com/jacky2060/Lumen/releases/tag/v0.2.6) [Source 3](https://github.com/jacky2060/Lumen/commit/30c9a8b1067793b4bcd32297bdd95683ddadb19a)

### Limitations

The publisher describes this gallery as an early prerelease with rough edges while core features settle. [Source 1](https://github.com/jacky2060/Lumen/blob/main/README.md) [Source 2](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/scripts/build-appimage.sh) [Source 3](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/ocr.rs) [Source 4](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/Cargo.toml) [Source 5](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/clip.rs) [Source 6](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-media/src/video.rs) [Source 7](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-preprocess/src/ocr.rs) [Source 8](https://github.com/jacky2060/Lumen/blob/30c9a8b1067793b4bcd32297bdd95683ddadb19a/crates/lumen-ml-ort/src/model_manager.rs)

### Get the tool

- [Repository](https://github.com/jacky2060/Lumen)
- [Documentation](https://github.com/jacky2060/Lumen/blob/main/README.md)

## BurnSub

Accessible media & assistive creation · Video, animation & film · Synchronizing song lyrics for karaoke and captions

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

Browser codec support varies. Burned text is fixed in the image, so keep an editable subtitle file too.

Scope: Deliver a captioned social cut that still displays text when a player has no subtitle controls.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Xley9/burnsub/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md)
- **Reproducible setup · documented:** The local setup uses npm, Transformers.js and browser media APIs. MP4 or MOV with AAC has a WebCodecs route. Other files may use MediaRecorder. No fixed operating system is specified. Reproduction unconfirmed. [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/package.json)
- **Maintenance and support · documented:** Revision dated 2026-11-28. Ongoing support is unconfirmed. [Source](https://github.com/Xley9/burnsub/commit/7d27925514bf85134c3502c7ec58d0bec195b8e8)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The model route uses onnx-community/whisper-small. Check its weight terms. The project describes account-free processing on the device. Existing subtitle import skips the model download. [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.ts) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/scripts/generate-images.mjs) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/package.json) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/videoLoader.ts) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/captionCleanup.ts) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.worker.ts)

Browser codec support varies. Burned text is fixed in the image, so keep an editable subtitle file too. Source review only. We did not install or run it.

### How it uses AI

Whisper Small produces a timed transcript locally in the browser. The editor composites styled captions into the picture. [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.ts) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/scripts/generate-images.mjs) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/package.json) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/videoLoader.ts) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/captionCleanup.ts) [Source](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.worker.ts)

### Introduction

Whisper Small produces a timed transcript locally in the browser. The editor composites styled captions into the picture. [Source 1](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md) [Source 2](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.ts) [Source 3](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/scripts/generate-images.mjs) [Source 4](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/package.json) [Source 5](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/videoLoader.ts) [Source 6](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/captionCleanup.ts) [Source 7](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.worker.ts)

### What it is good for

Deliver a captioned social cut that still displays text when a player has no subtitle controls. [Source 1](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md) [Source 2](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.ts) [Source 3](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/scripts/generate-images.mjs) [Source 4](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/package.json) [Source 5](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/videoLoader.ts) [Source 6](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/captionCleanup.ts) [Source 7](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.worker.ts)

### Demo & examples

Suggested exercise, untested. Compare a fast line of dialogue with the same passage played muted in a vertical crop. [Source 1](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md) [Source 2](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.ts) [Source 3](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/scripts/generate-images.mjs) [Source 4](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/package.json) [Source 5](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/videoLoader.ts) [Source 6](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/captionCleanup.ts) [Source 7](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.worker.ts)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md) [Source 2](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.ts) [Source 3](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/scripts/generate-images.mjs) [Source 4](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/package.json) [Source 5](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/videoLoader.ts) [Source 6](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/captionCleanup.ts) [Source 7](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.worker.ts)

1. From the project folder use npm install and npm run dev.
2. Open the development page in a browser and load a short clip with speech.
### First project

Use a copy of cleared material. [Source 1](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md) [Source 2](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.ts) [Source 3](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/scripts/generate-images.mjs) [Source 4](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/videoLoader.ts) [Source 5](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/captionCleanup.ts) [Source 6](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.worker.ts)

1. Generate captions and correct names and line breaks. Import SRT or VTT instead when you already have approved text.
2. Select a style and burn a copy. Compare sync near the end against the source.
### Hardware & software

Setup requirements [Source 1](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md) [Source 2](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.ts) [Source 3](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/scripts/generate-images.mjs) [Source 4](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/package.json) [Source 5](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/videoLoader.ts) [Source 6](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/captionCleanup.ts) [Source 7](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.worker.ts)

- **Hardware:** WebGPU supports half-precision inference. A quantized CPU route uses WebAssembly. Minimum RAM and VRAM are unspecified.
- **Software:** The local setup uses npm, Transformers.js and browser media APIs. MP4 or MOV with AAC has a WebCodecs route. Other files may use MediaRecorder. No fixed operating system is specified.
- **Platforms:** See the documented scope for Browser.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/Xley9/burnsub/blob/main/LICENSE) [Source 2](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md) [Source 3](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.ts) [Source 4](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/scripts/generate-images.mjs) [Source 5](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/package.json) [Source 6](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/videoLoader.ts) [Source 7](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/captionCleanup.ts) [Source 8](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.worker.ts)

- **Code:** MIT
- **Weights:** The model route uses onnx-community/whisper-small. Check its weight terms. The project describes account-free processing on the device. Existing subtitle import skips the model download.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

Browser codec support varies. Burned text is fixed in the image, so keep an editable subtitle file too. [Source 1](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md) [Source 2](https://github.com/Xley9/burnsub/commit/7d27925514bf85134c3502c7ec58d0bec195b8e8)

### Limitations

Browser codec support varies. Burned text is fixed in the image, so keep an editable subtitle file too. [Source 1](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md) [Source 2](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.ts) [Source 3](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/scripts/generate-images.mjs) [Source 4](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/package.json) [Source 5](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/videoLoader.ts) [Source 6](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/captionCleanup.ts) [Source 7](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/src/lib/editor/whisper.worker.ts)

### Get the tool

- [Repository](https://github.com/Xley9/burnsub)
- [Documentation](https://github.com/Xley9/burnsub/blob/7d27925514bf85134c3502c7ec58d0bec195b8e8/README.md)

## AE Motion MCP

Motion capture & character animation · Kinetic typography and motion design

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

A Windows 11 user on Portuguese After Effects 27.0.1 reported a misleading scripting-permission diagnostic. The issue closed.

Scope: Build a five-second title entrance that can be fine-tuned on the timeline.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/dha-aa/ae-motion/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md)
- **Reproducible setup · documented:** After Effects 2022 or later on macOS or Windows, Node.js, Git and a compatible MCP client. The guide gives a diagnostic command, node scripts/check.ts --ae. Reproduction unconfirmed. [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/package.json)
- **Maintenance and support · documented:** Revision dated 2026-12-24. A Windows 11 user on Portuguese After Effects 27.0.1 reported a misleading scripting-permission diagnostic. The issue closed. [Source](https://github.com/dha-aa/ae-motion/releases/tag/v2.28.4) [Source](https://github.com/dha-aa/ae-motion/commit/5bbb5f169998e90df62d703494f3b7c5756b5a6e) [Source](https://github.com/dha-aa/ae-motion/issues/73)
- **Independent use · documented:** A Windows 11 user on Portuguese After Effects 27.0.1 reported a misleading scripting-permission diagnostic. The issue closed. This report concerns an attempt and leaves reproducibility on the current build open. [Source](https://github.com/dha-aa/ae-motion/issues/73)
- **Models, services and costs · documented:** Adobe After Effects is a separate proprietary host. Confirm the model client's plan, costs and project access. Opening scripting permissions affects the host. [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/tools/audio.ts) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/image.ts) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/package.json) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/scripts/mcp-client.ts) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/host/commands/audio.ts) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/aerender.ts)

A closed report describes a false scripting-permission warning on a Portuguese installation. Check the active panel before changing permissions again. Source review only. We did not install or run it.

### How it uses AI

Claude can create an After Effects composition, text layers and editable keyframes through a local MCP server and an in-app panel. [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/tools/audio.ts) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/image.ts) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/package.json) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/scripts/mcp-client.ts) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/host/commands/audio.ts) [Source](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/aerender.ts)

### Introduction

Claude can create an After Effects composition, text layers and editable keyframes through a local MCP server and an in-app panel. [Source 1](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md) [Source 2](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/tools/audio.ts) [Source 3](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/image.ts) [Source 4](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/package.json) [Source 5](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/scripts/mcp-client.ts) [Source 6](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/host/commands/audio.ts) [Source 7](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/aerender.ts)

### What it is good for

Build a five-second title entrance that can be fine-tuned on the timeline. [Source 1](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md) [Source 2](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/tools/audio.ts) [Source 3](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/image.ts) [Source 4](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/package.json) [Source 5](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/scripts/mcp-client.ts) [Source 6](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/host/commands/audio.ts) [Source 7](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/aerender.ts)

### Demo & examples

Suggested exercise, untested. Make a copy of the composition and compare a linear entrance against one eased by hand. [Source 1](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md) [Source 2](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/tools/audio.ts) [Source 3](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/image.ts) [Source 4](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/package.json) [Source 5](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/scripts/mcp-client.ts) [Source 6](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/host/commands/audio.ts) [Source 7](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/aerender.ts)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md) [Source 2](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/tools/audio.ts) [Source 3](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/image.ts) [Source 4](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/package.json) [Source 5](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/scripts/mcp-client.ts) [Source 6](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/host/commands/audio.ts) [Source 7](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/aerender.ts)

1. Review the installer, then from a local ae-motion checkout with Node.js and Git use node scripts/update.ts.
2. Review the file and network scripting permission before enabling it in After Effects. Restart the host, open Window > Extensions > AE Motion MCP, keep it open and reconnect the client.
### First project

Use a copy of cleared material. [Source 1](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md) [Source 2](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/tools/audio.ts) [Source 3](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/image.ts) [Source 4](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/scripts/mcp-client.ts) [Source 5](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/host/commands/audio.ts) [Source 6](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/aerender.ts)

1. In a scratch project ask for a 1920 by 1080 composition with a title sliding into place over five seconds.
2. Preview the middle frame and adjust the layer keyframes by hand before rendering.
### Hardware & software

Setup requirements [Source 1](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md) [Source 2](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/tools/audio.ts) [Source 3](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/image.ts) [Source 4](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/package.json) [Source 5](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/scripts/mcp-client.ts) [Source 6](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/host/commands/audio.ts) [Source 7](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/aerender.ts)

- **Hardware:** The project specifies no independent RAM or GPU minimum for this title. Check the host's requirements.
- **Software:** After Effects 2022 or later on macOS or Windows, Node.js, Git and a compatible MCP client. The guide gives a diagnostic command, node scripts/check.ts --ae.
- **Platforms:** See the documented scope for macOS, Windows.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/dha-aa/ae-motion/blob/main/LICENSE) [Source 2](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md) [Source 3](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/tools/audio.ts) [Source 4](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/image.ts) [Source 5](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/package.json) [Source 6](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/scripts/mcp-client.ts) [Source 7](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/host/commands/audio.ts) [Source 8](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/aerender.ts)

- **Code:** MIT
- **Weights:** Adobe After Effects is a separate proprietary host. Confirm the model client's plan, costs and project access. Opening scripting permissions affects the host.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A Windows 11 user on Portuguese After Effects 27.0.1 reported a misleading scripting-permission diagnostic. The issue closed. [Source 1](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md) [Source 2](https://github.com/dha-aa/ae-motion/releases/tag/v2.28.4) [Source 3](https://github.com/dha-aa/ae-motion/commit/5bbb5f169998e90df62d703494f3b7c5756b5a6e) [Source 4](https://github.com/dha-aa/ae-motion/issues/73)

### Limitations

A closed report describes a false scripting-permission warning on a Portuguese installation. Check the active panel before changing permissions again. A Windows 11 user on Portuguese After Effects 27.0.1 reported a misleading scripting-permission diagnostic. The issue closed. [Source 1](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md) [Source 2](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/tools/audio.ts) [Source 3](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/image.ts) [Source 4](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/package.json) [Source 5](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/scripts/mcp-client.ts) [Source 6](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/host/commands/audio.ts) [Source 7](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/src/render/aerender.ts) [Source 8](https://github.com/dha-aa/ae-motion/issues/73)

### Get the tool

- [Repository](https://github.com/dha-aa/ae-motion)
- [Documentation](https://github.com/dha-aa/ae-motion/blob/5bbb5f169998e90df62d703494f3b7c5756b5a6e/README.md)

## chessvid

Creative learning & authoring · Storyboarding, narrative & comics · Video, animation & film

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

An open issue title flags reused narration after a backend switch. There is insufficient detail to establish the conditions.

Scope: Make a vertical chess lesson in which a spoken move and its arrow arrive together.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/w4lk3r/chessvid/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md)
- **Reproducible setup · documented:** The documented examples use a shell wrapper, Python and FFmpeg. The publisher does not establish a full operating system matrix. Reproduction unconfirmed. [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/pyproject.toml) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/requirements.txt)
- **Maintenance and support · documented:** Revision dated 2026-12-24. An open issue title flags reused narration after a backend switch. There is insufficient detail to establish the conditions. [Source](https://github.com/w4lk3r/chessvid/commit/9fd5af6ed61b860725295757ef0863dca85fa7e9) [Source](https://github.com/w4lk3r/chessvid/issues/18)
- **Independent use · unknown:** An open issue title flags reused narration after a backend switch. There is insufficient detail to establish the conditions. The evidence does not confirm independent use of the complete workflow. [Source](https://github.com/w4lk3r/chessvid/issues/18)
- **Models, services and costs · documented:** Voice rights, terms and charges depend on the TTS provider. Stockfish supplies optional position analysis. The score determines the board state. [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/render.py) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/segment.py) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/pyproject.toml) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/requirements.txt) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/cli.py) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/clip.py)

An open issue flags possible reuse of a previous narration after changing the speech command. Listen to the exported track before release. Source review only. We did not install or run it.

### How it uses AI

A pluggable speech model narrates a plan while a separate renderer resolves the recorded moves and draws the board. [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/render.py) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/segment.py) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/pyproject.toml) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/requirements.txt) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/cli.py) [Source](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/clip.py)

### Introduction

A pluggable speech model narrates a plan while a separate renderer resolves the recorded moves and draws the board. [Source 1](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md) [Source 2](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/render.py) [Source 3](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/segment.py) [Source 4](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/pyproject.toml) [Source 5](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/requirements.txt) [Source 6](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/cli.py) [Source 7](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/clip.py)

### What it is good for

Make a vertical chess lesson in which a spoken move and its arrow arrive together. [Source 1](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md) [Source 2](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/render.py) [Source 3](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/segment.py) [Source 4](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/pyproject.toml) [Source 5](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/requirements.txt) [Source 6](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/cli.py) [Source 7](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/clip.py)

### Demo & examples

Suggested exercise, untested. Use three moves from your own game. Ask a learner to identify the destination square from the narration alone. [Source 1](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md) [Source 2](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/render.py) [Source 3](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/segment.py) [Source 4](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/pyproject.toml) [Source 5](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/requirements.txt) [Source 6](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/cli.py) [Source 7](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/clip.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md) [Source 2](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/render.py) [Source 3](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/segment.py) [Source 4](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/pyproject.toml) [Source 5](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/requirements.txt) [Source 6](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/cli.py) [Source 7](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/clip.py)

1. Use Python 3.10 or later with FFmpeg. Create a virtual environment and install the supplied requirements, including Pillow and python-chess.
2. Set CHESSVID_TTS_CMD to a reviewed speech backend with matching voice, language and file output arguments. Configure Stockfish if using the evaluation bar.
### First project

Use a copy of cleared material. [Source 1](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md) [Source 2](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/render.py) [Source 3](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/segment.py) [Source 4](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/cli.py) [Source 5](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/clip.py)

1. Start with the example segment JSON and check the spoken coordinates and captions against its move list.
2. Render a silent timing pass with the segment command, then make the narrated version and compare the two.
### Hardware & software

Setup requirements [Source 1](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md) [Source 2](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/render.py) [Source 3](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/segment.py) [Source 4](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/pyproject.toml) [Source 5](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/requirements.txt) [Source 6](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/cli.py) [Source 7](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/clip.py)

- **Hardware:** The board renderer and selected speech backend may have different requirements. No common RAM or GPU minimum is documented.
- **Software:** The documented examples use a shell wrapper, Python and FFmpeg. The publisher does not establish a full operating system matrix.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/w4lk3r/chessvid/blob/main/LICENSE) [Source 2](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md) [Source 3](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/render.py) [Source 4](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/segment.py) [Source 5](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/pyproject.toml) [Source 6](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/requirements.txt) [Source 7](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/cli.py) [Source 8](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/clip.py)

- **Code:** MIT
- **Weights:** Voice rights, terms and charges depend on the TTS provider. Stockfish supplies optional position analysis. The score determines the board state.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

An open issue title flags reused narration after a backend switch. There is insufficient detail to establish the conditions. [Source 1](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md) [Source 2](https://github.com/w4lk3r/chessvid/commit/9fd5af6ed61b860725295757ef0863dca85fa7e9) [Source 3](https://github.com/w4lk3r/chessvid/issues/18)

### Limitations

An open issue flags possible reuse of a previous narration after changing the speech command. Listen to the exported track before release. An open issue title flags reused narration after a backend switch. There is insufficient detail to establish the conditions. [Source 1](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md) [Source 2](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/render.py) [Source 3](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/segment.py) [Source 4](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/pyproject.toml) [Source 5](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/requirements.txt) [Source 6](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/cli.py) [Source 7](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/chessvid/clip.py) [Source 8](https://github.com/w4lk3r/chessvid/issues/18)

### Get the tool

- [Repository](https://github.com/w4lk3r/chessvid)
- [Documentation](https://github.com/w4lk3r/chessvid/blob/9fd5af6ed61b860725295757ef0863dca85fa7e9/README.md)

## AudioSeparation

Audio, music & voice · Dialogue isolation and multitrack repair

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

A closed report describes a memory allocation failure with MDX vocal separation on an 8 GB GPU.

Scope: Prepare an instrumental bed and a voice stem for a remix of your recording.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Reviewed the entire GPL-3.0 software license, including source and redistribution requirements, warranty and liability language and application appendix. Only formatting and links differ from the reference. [Source](https://github.com/set-soft/AudioSeparation/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md)
- **Reproducible setup · documented:** The node route requires ComfyUI and the documented helper. A separate command-line route is also available. A full operating system matrix is unspecified. Reproduction unconfirmed. [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/pyproject.toml) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/requirements.txt)
- **Maintenance and support · documented:** Revision dated 2026-02-11. A closed report describes a memory allocation failure with MDX vocal separation on an 8 GB GPU. [Source](https://github.com/set-soft/AudioSeparation/commit/621bd2784e3d8d232b5b2e2a3265fcc0ca639511) [Source](https://github.com/set-soft/AudioSeparation/issues/5)
- **Independent use · documented:** A closed report describes a memory allocation failure with MDX vocal separation on an 8 GB GPU. This report concerns an attempt and leaves reproducibility on the current build open. [Source](https://github.com/set-soft/AudioSeparation/issues/5)
- **Models, services and costs · documented:** Check each checkpoint's redistribution terms and the recording rights. Model downloads are separate from the node code. No hosted inference fee is documented for this route. [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/tool/download_model.py) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/models_db.py) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/pyproject.toml) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/requirements.txt) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/load_model.py) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/load_audio.py) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/save_audio.py)

A user reported a GPU allocation error with the vocal node on an 8 GB setup. The issue closed and does not establish a universal threshold. Source review only. We did not install or run it.

### How it uses AI

MDX Net and Demucs separate vocal and instrumental material into editable audio stems. [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/tool/download_model.py) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/models_db.py) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/pyproject.toml) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/requirements.txt) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/load_model.py) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/load_audio.py) [Source](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/save_audio.py)

### Introduction

MDX Net and Demucs separate vocal and instrumental material into editable audio stems. [Source 1](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md) [Source 2](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/tool/download_model.py) [Source 3](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/models_db.py) [Source 4](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/pyproject.toml) [Source 5](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/requirements.txt) [Source 6](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/load_model.py) [Source 7](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/load_audio.py) [Source 8](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/save_audio.py)

### What it is good for

Prepare an instrumental bed and a voice stem for a remix of your recording. [Source 1](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md) [Source 2](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/tool/download_model.py) [Source 3](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/models_db.py) [Source 4](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/pyproject.toml) [Source 5](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/requirements.txt) [Source 6](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/load_model.py) [Source 7](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/load_audio.py) [Source 8](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/save_audio.py)

### Demo & examples

Suggested exercise, untested. Compare an isolated verse with a dense chorus and mark any backing vocals that leak into the wrong stem. [Source 1](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md) [Source 2](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/tool/download_model.py) [Source 3](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/models_db.py) [Source 4](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/pyproject.toml) [Source 5](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/requirements.txt) [Source 6](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/load_model.py) [Source 7](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/load_audio.py) [Source 8](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/save_audio.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md) [Source 2](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/tool/download_model.py) [Source 3](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/models_db.py) [Source 4](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/pyproject.toml) [Source 5](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/requirements.txt) [Source 6](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/load_model.py) [Source 7](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/load_audio.py) [Source 8](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/save_audio.py)

1. In ComfyUI Manager look up Audio Separation. The manual route places the checkout under custom_nodes and uses pip install seconohe in the host environment.
2. Restart ComfyUI and check for the audio/separation category.
### First project

Use a copy of cleared material. [Source 1](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md) [Source 2](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/tool/download_model.py) [Source 3](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/models_db.py) [Source 4](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/load_model.py) [Source 5](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/load_audio.py) [Source 6](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/save_audio.py)

1. Search for MDX and choose a vocal node for a short source clip.
2. Compare its complement with the dedicated instrumental node and listen for leakage under consonants.
### Hardware & software

Setup requirements [Source 1](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md) [Source 2](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/tool/download_model.py) [Source 3](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/models_db.py) [Source 4](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/pyproject.toml) [Source 5](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/requirements.txt) [Source 6](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/load_model.py) [Source 7](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/load_audio.py) [Source 8](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/save_audio.py)

- **Hardware:** The publisher lists MDX models around 21 to 65 MB and larger Demucs downloads. These file sizes do not establish a VRAM minimum.
- **Software:** The node route requires ComfyUI and the documented helper. A separate command-line route is also available. A full operating system matrix is unspecified.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/set-soft/AudioSeparation/blob/main/LICENSE) [Source 2](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md) [Source 3](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/tool/download_model.py) [Source 4](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/models_db.py) [Source 5](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/pyproject.toml) [Source 6](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/requirements.txt) [Source 7](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/load_model.py) [Source 8](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/load_audio.py) [Source 9](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/save_audio.py)

- **Code:** GPL-3.0
- **Weights:** Check each checkpoint's redistribution terms and the recording rights. Model downloads are separate from the node code. No hosted inference fee is documented for this route.
- **Commercial:** Check copyleft and corresponding source obligations when distributing the software or modified builds. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A closed report describes a memory allocation failure with MDX vocal separation on an 8 GB GPU. [Source 1](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md) [Source 2](https://github.com/set-soft/AudioSeparation/commit/621bd2784e3d8d232b5b2e2a3265fcc0ca639511) [Source 3](https://github.com/set-soft/AudioSeparation/issues/5)

### Limitations

A user reported a GPU allocation error with the vocal node on an 8 GB setup. The issue closed and does not establish a universal threshold. A closed report describes a memory allocation failure with MDX vocal separation on an 8 GB GPU. [Source 1](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md) [Source 2](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/tool/download_model.py) [Source 3](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/models_db.py) [Source 4](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/pyproject.toml) [Source 5](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/requirements.txt) [Source 6](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/db/load_model.py) [Source 7](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/load_audio.py) [Source 8](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/src/nodes/utils/save_audio.py) [Source 9](https://github.com/set-soft/AudioSeparation/issues/5)

### Get the tool

- [Repository](https://github.com/set-soft/AudioSeparation)
- [Documentation](https://github.com/set-soft/AudioSeparation/blob/621bd2784e3d8d232b5b2e2a3265fcc0ca639511/README.md)

## REAPER MCP by xDarkzX

Audio, music & voice · Editing, captions & post-production

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

An open report describes a refused connection on macOS Sequoia with bridge 0.8.3 and Claude Desktop.

Scope: Inspect a session before deciding whether a collaborator needs an extra effect plug-in.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/xDarkzx/Reaper-MCP/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md)
- **Reproducible setup · unknown:** The README covers Windows, macOS and Linux setup. The bridge uses REAPER, Python, Lua and a compatible MCP client. Full reproduction remains unresolved. [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/mix_engine/detect.py) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_scripts/reaper_mcp_server.lua) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/pyproject.toml) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/main.py) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/cc_map.py) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/safety.py)
- **Maintenance and support · documented:** Revision dated 2026-12-12. An open report describes a refused connection on macOS Sequoia with bridge 0.8.3 and Claude Desktop. [Source](https://github.com/xDarkzx/Reaper-MCP/releases/tag/v0.8.3) [Source](https://github.com/xDarkzx/Reaper-MCP/commit/8c45f4fb34af244ab317698777631bd0d627e218) [Source](https://github.com/xDarkzx/Reaper-MCP/issues/57)
- **Independent use · documented:** An open report describes a refused connection on macOS Sequoia with bridge 0.8.3 and Claude Desktop. This report concerns an attempt and leaves reproducibility on the current build open. [Source](https://github.com/xDarkzx/Reaper-MCP/issues/57)
- **Models, services and costs · documented:** License REAPER and third-party effects separately. The assistant may use a local model or a paid service. Review access to project details. [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/mix_engine/detect.py) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_scripts/reaper_mcp_server.lua) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/pyproject.toml) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/main.py) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/cc_map.py) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/safety.py)

An open report describes connection failures on macOS with version 0.8.3. Verify a read-only request works and keep a separate session backup. Source review only. We did not install or run it.

### How it uses AI

An MCP assistant asks a Lua bridge in REAPER for project information, available effects and mix operations. [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/mix_engine/detect.py) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_scripts/reaper_mcp_server.lua) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/pyproject.toml) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/main.py) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/cc_map.py) [Source](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/safety.py)

### Introduction

An MCP assistant asks a Lua bridge in REAPER for project information, available effects and mix operations. [Source 1](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md) [Source 2](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/mix_engine/detect.py) [Source 3](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_scripts/reaper_mcp_server.lua) [Source 4](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/pyproject.toml) [Source 5](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/main.py) [Source 6](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/cc_map.py) [Source 7](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/safety.py)

### What it is good for

Inspect a session before deciding whether a collaborator needs an extra effect plug-in. [Source 1](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md) [Source 2](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/mix_engine/detect.py) [Source 3](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_scripts/reaper_mcp_server.lua) [Source 4](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/pyproject.toml) [Source 5](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/main.py) [Source 6](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/cc_map.py) [Source 7](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/safety.py)

### Demo & examples

Suggested exercise, untested. Compare the inventory on two workstations and list a built-in substitute for one missing effect. [Source 1](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md) [Source 2](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/mix_engine/detect.py) [Source 3](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_scripts/reaper_mcp_server.lua) [Source 4](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/pyproject.toml) [Source 5](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/main.py) [Source 6](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/cc_map.py) [Source 7](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/safety.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md) [Source 2](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/mix_engine/detect.py) [Source 3](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_scripts/reaper_mcp_server.lua) [Source 4](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/pyproject.toml) [Source 5](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/main.py) [Source 6](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/cc_map.py) [Source 7](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/safety.py)

1. From a reviewed checkout install the Python package with pip install -e . and register reaper-mcp with the client.
2. In REAPER open the action list, load reaper_scripts/reaper_mcp_server.lua as a ReaScript and run it.
### First project

Use a copy of cleared material. [Source 1](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md) [Source 2](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/mix_engine/detect.py) [Source 3](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_scripts/reaper_mcp_server.lua) [Source 4](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/main.py) [Source 5](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/cc_map.py) [Source 6](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/safety.py)

1. Open a copy of the session and request a project overview.
2. Ask for the installed effects inventory and match it to the session before proposing any edits.
### Hardware & software

Setup requirements [Source 1](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md) [Source 2](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/mix_engine/detect.py) [Source 3](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_scripts/reaper_mcp_server.lua) [Source 4](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/pyproject.toml) [Source 5](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/main.py) [Source 6](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/cc_map.py) [Source 7](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/safety.py)

- **Hardware:** No common RAM or GPU minimum is specified. Local model requirements depend on the selected assistant.
- **Software:** The README covers Windows, macOS and Linux setup. The bridge uses REAPER, Python, Lua and a compatible MCP client.
- **Platforms:** See the documented scope for macOS, Windows, Linux.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/xDarkzx/Reaper-MCP/blob/main/LICENSE) [Source 2](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md) [Source 3](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/mix_engine/detect.py) [Source 4](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_scripts/reaper_mcp_server.lua) [Source 5](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/pyproject.toml) [Source 6](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/main.py) [Source 7](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/cc_map.py) [Source 8](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/safety.py)

- **Code:** Apache-2.0
- **Weights:** License REAPER and third-party effects separately. The assistant may use a local model or a paid service. Review access to project details.
- **Commercial:** Review notice, change and patent terms before distribution. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

An open report describes a refused connection on macOS Sequoia with bridge 0.8.3 and Claude Desktop. [Source 1](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md) [Source 2](https://github.com/xDarkzx/Reaper-MCP/releases/tag/v0.8.3) [Source 3](https://github.com/xDarkzx/Reaper-MCP/commit/8c45f4fb34af244ab317698777631bd0d627e218) [Source 4](https://github.com/xDarkzx/Reaper-MCP/issues/57)

### Limitations

An open report describes connection failures on macOS with version 0.8.3. Verify a read-only request works and keep a separate session backup. An open report describes a refused connection on macOS Sequoia with bridge 0.8.3 and Claude Desktop. [Source 1](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md) [Source 2](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/mix_engine/detect.py) [Source 3](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_scripts/reaper_mcp_server.lua) [Source 4](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/pyproject.toml) [Source 5](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/main.py) [Source 6](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/cc_map.py) [Source 7](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/reaper_mcp/safety.py) [Source 8](https://github.com/xDarkzx/Reaper-MCP/issues/57)

### Get the tool

- [Repository](https://github.com/xDarkzx/Reaper-MCP)
- [Documentation](https://github.com/xDarkzx/Reaper-MCP/blob/8c45f4fb34af244ab317698777631bd0d627e218/README.md)

## FL Studio MCP by Zierax

Audio, music & voice · Interactive, immersive & live media

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

A Windows 10 user reports that the server started but the FL Studio 21.0.3 integration failed.

Scope: Find the channels feeding a busy mix and plan a clearer naming scheme.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Zierax/fl-studio-mcp/blob/master/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md)
- **Reproducible setup · unknown:** The publisher lists FL Studio 20.7 or later on Windows or macOS, Python 3.10 or later and a virtual MIDI port. The client example uses uv. Full reproduction remains unresolved. [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.sh) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.ps1) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/pyproject.toml) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/fl_controller/device_FLStudioMCP.py) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/server.py) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/__init__.py)
- **Maintenance and support · documented:** Revision dated 2026-12-10. A Windows 10 user reports that the server started but the FL Studio 21.0.3 integration failed. [Source](https://github.com/Zierax/fl-studio-mcp/releases/tag/v1.4.0) [Source](https://github.com/Zierax/fl-studio-mcp/commit/58007b4c52fa97043bd4d87ad949ffe01def6cc7) [Source](https://github.com/Zierax/fl-studio-mcp/issues/2)
- **Independent use · documented:** A Windows 10 user reports that the server started but the FL Studio 21.0.3 integration failed. This report concerns an attempt and leaves reproducibility on the current build open. [Source](https://github.com/Zierax/fl-studio-mcp/issues/2)
- **Models, services and costs · documented:** The commercial host and any model plan are separate. Check controller permissions, client charges and which project details are shared. [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.sh) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.ps1) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/pyproject.toml) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/fl_controller/device_FLStudioMCP.py) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/server.py) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/__init__.py)

A Windows 10 user reported an unsuccessful connection on FL Studio 21.0.3 despite a running server. Verify communication in both directions before relying on automation. Source review only. We did not install or run it.

### How it uses AI

An AI client uses an MCP server and a MIDI controller script to inspect the FL Studio channel rack and adjust mixer controls. [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.sh) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.ps1) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/pyproject.toml) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/fl_controller/device_FLStudioMCP.py) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/server.py) [Source](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/__init__.py)

### Introduction

An AI client uses an MCP server and a MIDI controller script to inspect the FL Studio channel rack and adjust mixer controls. [Source 1](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md) [Source 2](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.sh) [Source 3](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.ps1) [Source 4](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/pyproject.toml) [Source 5](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/fl_controller/device_FLStudioMCP.py) [Source 6](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/server.py) [Source 7](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/__init__.py)

### What it is good for

Find the channels feeding a busy mix and plan a clearer naming scheme. [Source 1](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md) [Source 2](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.sh) [Source 3](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.ps1) [Source 4](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/pyproject.toml) [Source 5](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/fl_controller/device_FLStudioMCP.py) [Source 6](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/server.py) [Source 7](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/__init__.py)

### Demo & examples

Suggested exercise, untested. Compare the rack listing with a screenshot and restore the original level after the test. [Source 1](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md) [Source 2](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.sh) [Source 3](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.ps1) [Source 4](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/pyproject.toml) [Source 5](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/fl_controller/device_FLStudioMCP.py) [Source 6](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/server.py) [Source 7](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/__init__.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md) [Source 2](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.sh) [Source 3](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.ps1) [Source 4](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/pyproject.toml) [Source 5](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/fl_controller/device_FLStudioMCP.py) [Source 6](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/server.py) [Source 7](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/__init__.py)

1. Install the controller according to the setup guide and configure a virtual port with loopMIDI on Windows or the IAC Driver on macOS.
2. Refresh MIDI scripts. Choose FL Studio MCP Controller for the input, enable it and register the documented uv server command with the client.
### First project

Use a copy of cleared material. [Source 1](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md) [Source 2](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.sh) [Source 3](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.ps1) [Source 4](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/fl_controller/device_FLStudioMCP.py) [Source 5](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/server.py) [Source 6](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/__init__.py)

1. Ask for fl_diagnostics and check the selected port before opening a disposable project copy.
2. Request a channel listing, compare it to the rack and preview a single level change.
### Hardware & software

Setup requirements [Source 1](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md) [Source 2](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.sh) [Source 3](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.ps1) [Source 4](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/pyproject.toml) [Source 5](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/fl_controller/device_FLStudioMCP.py) [Source 6](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/server.py) [Source 7](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/__init__.py)

- **Hardware:** No hardware MIDI controller is specified for the virtual port. RAM and GPU minimums are undocumented.
- **Software:** The publisher lists FL Studio 20.7 or later on Windows or macOS, Python 3.10 or later and a virtual MIDI port. The client example uses uv.
- **Platforms:** See the documented scope for macOS, Windows.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/Zierax/fl-studio-mcp/blob/master/LICENSE) [Source 2](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md) [Source 3](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.sh) [Source 4](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.ps1) [Source 5](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/pyproject.toml) [Source 6](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/fl_controller/device_FLStudioMCP.py) [Source 7](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/server.py) [Source 8](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/__init__.py)

- **Code:** MIT
- **Weights:** The commercial host and any model plan are separate. Check controller permissions, client charges and which project details are shared.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A Windows 10 user reports that the server started but the FL Studio 21.0.3 integration failed. [Source 1](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md) [Source 2](https://github.com/Zierax/fl-studio-mcp/releases/tag/v1.4.0) [Source 3](https://github.com/Zierax/fl-studio-mcp/commit/58007b4c52fa97043bd4d87ad949ffe01def6cc7) [Source 4](https://github.com/Zierax/fl-studio-mcp/issues/2)

### Limitations

A Windows 10 user reported an unsuccessful connection on FL Studio 21.0.3 despite a running server. Verify communication in both directions before relying on automation. A Windows 10 user reports that the server started but the FL Studio 21.0.3 integration failed. [Source 1](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md) [Source 2](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.sh) [Source 3](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/scripts/install_mcp_for_claude.ps1) [Source 4](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/pyproject.toml) [Source 5](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/fl_controller/device_FLStudioMCP.py) [Source 6](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/server.py) [Source 7](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/src/fl_studio_mcp/__init__.py) [Source 8](https://github.com/Zierax/fl-studio-mcp/issues/2)

### Get the tool

- [Repository](https://github.com/Zierax/fl-studio-mcp)
- [Documentation](https://github.com/Zierax/fl-studio-mcp/blob/58007b4c52fa97043bd4d87ad949ffe01def6cc7/README.md)

## IBCLN

Photographs through glass and reflection separation · Photography, restoration & color · Images & design

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

One user reported HTTP 403 on model and dataset downloads. The issue is closed and current availability remains uncertain.

Scope: Compare a storefront photograph with an estimate of the display behind the window.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read the complete BSD 2-Clause grant and matching source/binary notice and warranty/liability conditions. [Source](https://github.com/JHL-HUST/IBCLN/blob/master/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md)
- **Reproducible setup · unknown:** Linux, Python 3 and PyTorch are listed. The example evaluates paired files, leaving a standalone single-photo interface unconfirmed. Full reproduction remains unresolved. [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/util/image_pool.py) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/data/image_folder.py) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/base_model.py) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/IBCLN_model.py) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/vgg.py)
- **Maintenance and support · documented:** Revision dated 2021-07-02. One user reported HTTP 403 on model and dataset downloads. The issue is closed and current availability remains uncertain. [Source](https://github.com/JHL-HUST/IBCLN/commit/66056ffd83e873536cf26b76fa9532a40cbfa7fa) [Source](https://github.com/JHL-HUST/IBCLN/issues/15)
- **Independent use · documented:** One user reported HTTP 403 on model and dataset downloads. The issue is closed and current availability remains uncertain. This report concerns an attempt and leaves reproducibility on the current build open. [Source](https://github.com/JHL-HUST/IBCLN/issues/15)
- **Models, services and costs · unknown:** Check separate dataset and model permissions. No hosted price is documented. Access to the files and the ability to reproduce the original test remain open. [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/util/image_pool.py) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/data/image_folder.py) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/base_model.py) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/IBCLN_model.py) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/vgg.py)

A closed report describes revoked download access. Checkpoint availability is unconfirmed. Preserve original details that a separator might remove. Source review only. We did not install or run it.

### How it uses AI

A cascaded neural network estimates the scene behind glass and the reflected layer from a single image. [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/util/image_pool.py) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/data/image_folder.py) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/base_model.py) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/IBCLN_model.py) [Source](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/vgg.py)

### Introduction

A cascaded neural network estimates the scene behind glass and the reflected layer from a single image. [Source 1](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md) [Source 2](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/util/image_pool.py) [Source 3](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/data/image_folder.py) [Source 4](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/base_model.py) [Source 5](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/IBCLN_model.py) [Source 6](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/vgg.py)

### What it is good for

Compare a storefront photograph with an estimate of the display behind the window. [Source 1](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md) [Source 2](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/util/image_pool.py) [Source 3](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/data/image_folder.py) [Source 4](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/base_model.py) [Source 5](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/IBCLN_model.py) [Source 6](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/vgg.py)

### Demo & examples

Suggested exercise, untested. Photograph a display with and without a reflected lamp and compare the edges of lettering across the pair. [Source 1](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md) [Source 2](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/util/image_pool.py) [Source 3](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/data/image_folder.py) [Source 4](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/base_model.py) [Source 5](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/IBCLN_model.py) [Source 6](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/vgg.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md) [Source 2](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/util/image_pool.py) [Source 3](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/data/image_folder.py) [Source 4](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/base_model.py) [Source 5](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/IBCLN_model.py) [Source 6](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/vgg.py)

1. Use the documented Linux and Python 3 environment and install a compatible PyTorch build.
2. Confirm access to the pretrained model and put its extracted files in checkpoints/IBCLN. The example also calls for paired test data.
### First project

Use a copy of cleared material. [Source 1](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md) [Source 2](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/util/image_pool.py) [Source 3](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/data/image_folder.py) [Source 4](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/base_model.py) [Source 5](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/IBCLN_model.py) [Source 6](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/vgg.py)

1. For the published evaluation, place matching transmission and input images in datasets/reflection/testA1 and datasets/reflection/testB respectively.
2. The guide uses bash test.sh. Compare fine lettering and faint highlights with the clean reference.
### Hardware & software

Setup requirements [Source 1](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md) [Source 2](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/util/image_pool.py) [Source 3](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/data/image_folder.py) [Source 4](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/base_model.py) [Source 5](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/IBCLN_model.py) [Source 6](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/vgg.py)

- **Hardware:** The README lists CPU or an NVIDIA GPU with CUDA and cuDNN. The sample command selects GPU 0. Minimum RAM and VRAM are unspecified.
- **Software:** Linux, Python 3 and PyTorch are listed. The example evaluates paired files, leaving a standalone single-photo interface unconfirmed.
- **Platforms:** See the documented scope for Linux.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/JHL-HUST/IBCLN/blob/master/LICENSE) [Source 2](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md) [Source 3](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/util/image_pool.py) [Source 4](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/data/image_folder.py) [Source 5](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/base_model.py) [Source 6](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/IBCLN_model.py) [Source 7](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/vgg.py)

- **Code:** BSD-2-Clause
- **Weights:** Check separate dataset and model permissions. No hosted price is documented. Access to the files and the ability to reproduce the original test remain open.
- **Commercial:** Check the full software redistribution and attribution conditions before publishing a modified build. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

One user reported HTTP 403 on model and dataset downloads. The issue is closed and current availability remains uncertain. [Source 1](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md) [Source 2](https://github.com/JHL-HUST/IBCLN/commit/66056ffd83e873536cf26b76fa9532a40cbfa7fa) [Source 3](https://github.com/JHL-HUST/IBCLN/issues/15)

### Limitations

A closed report describes revoked download access. Checkpoint availability is unconfirmed. Preserve original details that a separator might remove. One user reported HTTP 403 on model and dataset downloads. The issue is closed and current availability remains uncertain. [Source 1](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md) [Source 2](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/util/image_pool.py) [Source 3](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/data/image_folder.py) [Source 4](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/base_model.py) [Source 5](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/IBCLN_model.py) [Source 6](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/models/vgg.py) [Source 7](https://github.com/JHL-HUST/IBCLN/issues/15)

### Get the tool

- [Repository](https://github.com/JHL-HUST/IBCLN)
- [Documentation](https://github.com/JHL-HUST/IBCLN/blob/66056ffd83e873536cf26b76fa9532a40cbfa7fa/README.md)

## Nexus Clip AI

Accessible media & assistive creation · Editing, captions & post-production · Video, animation & film

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

MP4 embedding can fail for some input codecs. Keep a timed subtitle file alongside the original.

Scope: Prepare sidecar captions for a Windows screening laptop without a dedicated GPU.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md)
- **Reproducible setup · documented:** Windows and Python 3.12 are specified. The project offers tiny, base and small Whisper models. Reproduction unconfirmed. [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/requirements.txt)
- **Maintenance and support · documented:** Revision dated 2026-11-21. Ongoing support is unconfirmed. [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/releases/tag/v0.1.1) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/commit/fc589b27f63823d1b026d1448ef7c052bac30b3c)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The publisher describes local use after the first download without a cloud transcription account. Verify the selected model's terms separately. [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/video.py) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/transcribe.py) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/requirements.txt) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/app.py) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/ui.py) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/__init__.py)

MP4 embedding can fail for some input codecs. Keep a timed subtitle file alongside the original. Source review only. We did not install or run it.

### How it uses AI

Faster-Whisper transcribes speech on the CPU and returns editable subtitle rows with start and end times. [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/video.py) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/transcribe.py) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/requirements.txt) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/app.py) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/ui.py) [Source](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/__init__.py)

### Introduction

Faster-Whisper transcribes speech on the CPU and returns editable subtitle rows with start and end times. [Source 1](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md) [Source 2](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/video.py) [Source 3](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/transcribe.py) [Source 4](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/requirements.txt) [Source 5](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/app.py) [Source 6](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/ui.py) [Source 7](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/__init__.py)

### What it is good for

Prepare sidecar captions for a Windows screening laptop without a dedicated GPU. [Source 1](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md) [Source 2](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/video.py) [Source 3](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/transcribe.py) [Source 4](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/requirements.txt) [Source 5](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/app.py) [Source 6](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/ui.py) [Source 7](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/__init__.py)

### Demo & examples

Suggested exercise, untested. Transcribe a softly spoken name with tiny and small, then compare both results against a written cue sheet. [Source 1](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md) [Source 2](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/video.py) [Source 3](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/transcribe.py) [Source 4](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/requirements.txt) [Source 5](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/app.py) [Source 6](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/ui.py) [Source 7](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/__init__.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md) [Source 2](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/video.py) [Source 3](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/transcribe.py) [Source 4](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/requirements.txt) [Source 5](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/app.py) [Source 6](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/ui.py) [Source 7](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/__init__.py)

1. Use the documented Python 3.12 setup. Inspect setup.bat and run.bat before using the first to create the local environment and the second to launch the interface.
2. Allow for an initial connection to obtain dependencies and a Whisper model.
### First project

Use a copy of cleared material. [Source 1](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md) [Source 2](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/video.py) [Source 3](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/transcribe.py) [Source 4](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/app.py) [Source 5](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/ui.py) [Source 6](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/__init__.py)

1. Choose Open video or audio, select tiny and use Transcribe locally on a short excerpt.
2. Double-click a row to correct words or times, then save an SRT or VTT and check it in the screening player.
### Hardware & software

Setup requirements [Source 1](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md) [Source 2](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/video.py) [Source 3](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/transcribe.py) [Source 4](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/requirements.txt) [Source 5](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/app.py) [Source 6](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/ui.py) [Source 7](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/__init__.py)

- **Hardware:** The documented CPU route uses int8. A dedicated GPU is optional. No fixed RAM or disk minimum is stated.
- **Software:** Windows and Python 3.12 are specified. The project offers tiny, base and small Whisper models.
- **Platforms:** See the documented scope for Windows.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/main/LICENSE) [Source 2](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md) [Source 3](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/video.py) [Source 4](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/transcribe.py) [Source 5](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/requirements.txt) [Source 6](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/app.py) [Source 7](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/ui.py) [Source 8](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/__init__.py)

- **Code:** MIT
- **Weights:** The publisher describes local use after the first download without a cloud transcription account. Verify the selected model's terms separately.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

MP4 embedding can fail for some input codecs. Keep a timed subtitle file alongside the original. [Source 1](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md) [Source 2](https://github.com/danyyyy-03/NEXUS_Clip_AI/releases/tag/v0.1.1) [Source 3](https://github.com/danyyyy-03/NEXUS_Clip_AI/commit/fc589b27f63823d1b026d1448ef7c052bac30b3c)

### Limitations

MP4 embedding can fail for some input codecs. Keep a timed subtitle file alongside the original. [Source 1](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md) [Source 2](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/video.py) [Source 3](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/transcribe.py) [Source 4](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/requirements.txt) [Source 5](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/app.py) [Source 6](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/ui.py) [Source 7](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/nexus_clip/__init__.py)

### Get the tool

- [Repository](https://github.com/danyyyy-03/NEXUS_Clip_AI)
- [Documentation](https://github.com/danyyyy-03/NEXUS_Clip_AI/blob/fc589b27f63823d1b026d1448ef7c052bac30b3c/README.md)

## ComfyUI Video As Prompt

Video, animation & film · Motion capture & character animation

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

An independent user described nearly 30 minutes for a default 832 by 480 generation attempt on a 5090. Output quality was left open.

Scope: Test whether the swing of a hanging lamp transfers to a drawing without dragging the background with it.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/main/LICENSE) [Source](https://huggingface.co/ByteDance/Video-As-Prompt-Wan2.1-14B)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md)
- **Reproducible setup · documented:** ComfyUI and a bundled modified Diffusers implementation are documented. No complete supported operating system list is supplied. Reproduction unconfirmed. [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/pyproject.toml) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/requirements.txt)
- **Maintenance and support · documented:** Revision dated 2026-12-24. An independent user described nearly 30 minutes for a default 832 by 480 generation attempt on a 5090. Output quality was left open. [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/commit/cea9335b593420b3fbd1ac647624d1c60de4a889) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/issues/1)
- **Independent use · documented:** An independent user described nearly 30 minutes for a default 832 by 480 generation attempt on a 5090. Output quality was left open. This report concerns an attempt and leaves reproducibility on the current build open. [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/issues/1)
- **Models, services and costs · documented:** Check the separate ByteDance Video-As-Prompt-Wan2.1-14B terms and rights in the reference footage. Inference time and local compute costs vary. [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/image_processor.py) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/vq_model.py) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/pyproject.toml) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/requirements.txt) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/video_processor.py) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/auto_model.py) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/embeddings.py) [Source](https://huggingface.co/ByteDance/Video-As-Prompt-Wan2.1-14B)

A user with a 5090 reported nearly 30 minutes for an 832 by 480 attempt. There is no comparable independent quality assessment for the finished output. Source review only. We did not install or run it.

### How it uses AI

Video-As-Prompt uses Wan2.1 to transfer motion, style or an effect from a reference video to an input still. [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/image_processor.py) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/vq_model.py) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/pyproject.toml) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/requirements.txt) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/video_processor.py) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/auto_model.py) [Source](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/embeddings.py) [Source](https://huggingface.co/ByteDance/Video-As-Prompt-Wan2.1-14B)

### Introduction

Video-As-Prompt uses Wan2.1 to transfer motion, style or an effect from a reference video to an input still. [Source 1](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md) [Source 2](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/image_processor.py) [Source 3](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/vq_model.py) [Source 4](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/pyproject.toml) [Source 5](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/requirements.txt) [Source 6](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/video_processor.py) [Source 7](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/auto_model.py) [Source 8](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/embeddings.py) [Source 9](https://huggingface.co/ByteDance/Video-As-Prompt-Wan2.1-14B)

### What it is good for

Test whether the swing of a hanging lamp transfers to a drawing without dragging the background with it. [Source 1](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md) [Source 2](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/image_processor.py) [Source 3](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/vq_model.py) [Source 4](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/pyproject.toml) [Source 5](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/requirements.txt) [Source 6](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/video_processor.py) [Source 7](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/auto_model.py) [Source 8](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/embeddings.py) [Source 9](https://huggingface.co/ByteDance/Video-As-Prompt-Wan2.1-14B)

### Demo & examples

Suggested exercise, untested. Mark the source's left and right extremes, then compare the generated motion at those points and along the static border. [Source 1](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md) [Source 2](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/image_processor.py) [Source 3](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/vq_model.py) [Source 4](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/pyproject.toml) [Source 5](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/requirements.txt) [Source 6](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/video_processor.py) [Source 7](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/auto_model.py) [Source 8](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/embeddings.py) [Source 9](https://huggingface.co/ByteDance/Video-As-Prompt-Wan2.1-14B)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md) [Source 2](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/image_processor.py) [Source 3](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/vq_model.py) [Source 4](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/pyproject.toml) [Source 5](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/requirements.txt) [Source 6](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/video_processor.py) [Source 7](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/auto_model.py) [Source 8](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/embeddings.py) [Source 9](https://huggingface.co/ByteDance/Video-As-Prompt-Wan2.1-14B)

1. Find ComfyUI-Video-As-Prompt in the node manager. For a manual install, follow the checkout instructions and install requirements in ComfyUI's Python environment.
2. Restart, locate WAN/VAP and plan for the first model download.
### First project

Use a copy of cleared material. [Source 1](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md) [Source 2](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/image_processor.py) [Source 3](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/vq_model.py) [Source 4](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/video_processor.py) [Source 5](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/auto_model.py) [Source 6](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/embeddings.py) [Source 7](https://huggingface.co/ByteDance/Video-As-Prompt-Wan2.1-14B)

1. Connect one still and reference frames. Describe the target and the reference motion separately.
2. Start with a short run at the documented 832 by 480 default and inspect frames around the direction change.
### Hardware & software

Setup requirements [Source 1](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md) [Source 2](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/image_processor.py) [Source 3](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/vq_model.py) [Source 4](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/pyproject.toml) [Source 5](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/requirements.txt) [Source 6](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/video_processor.py) [Source 7](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/auto_model.py) [Source 8](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/embeddings.py) [Source 9](https://huggingface.co/ByteDance/Video-As-Prompt-Wan2.1-14B)

- **Hardware:** The default model download is 65.9 GB. The loader offers CPU, CUDA and automatic selection. The model size is a storage figure. Minimum VRAM is unspecified.
- **Software:** ComfyUI and a bundled modified Diffusers implementation are documented. No complete supported operating system list is supplied.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/main/LICENSE) [Source 2](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md) [Source 3](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/image_processor.py) [Source 4](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/vq_model.py) [Source 5](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/pyproject.toml) [Source 6](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/requirements.txt) [Source 7](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/video_processor.py) [Source 8](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/auto_model.py) [Source 9](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/embeddings.py) [Source 10](https://huggingface.co/ByteDance/Video-As-Prompt-Wan2.1-14B)

- **Code:** Apache-2.0
- **Weights:** Check the separate ByteDance Video-As-Prompt-Wan2.1-14B terms and rights in the reference footage. Inference time and local compute costs vary.
- **Commercial:** Review notice, change and patent terms before distribution. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

An independent user described nearly 30 minutes for a default 832 by 480 generation attempt on a 5090. Output quality was left open. [Source 1](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md) [Source 2](https://github.com/okdalto/ComfyUI-Video-As-Prompt/commit/cea9335b593420b3fbd1ac647624d1c60de4a889) [Source 3](https://github.com/okdalto/ComfyUI-Video-As-Prompt/issues/1)

### Limitations

A user with a 5090 reported nearly 30 minutes for an 832 by 480 attempt. There is no comparable independent quality assessment for the finished output. An independent user described nearly 30 minutes for a default 832 by 480 generation attempt on a 5090. Output quality was left open. [Source 1](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md) [Source 2](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/image_processor.py) [Source 3](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/vq_model.py) [Source 4](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/pyproject.toml) [Source 5](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/requirements.txt) [Source 6](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/video_processor.py) [Source 7](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/auto_model.py) [Source 8](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/diffusers_vap/models/embeddings.py) [Source 9](https://huggingface.co/ByteDance/Video-As-Prompt-Wan2.1-14B) [Source 10](https://github.com/okdalto/ComfyUI-Video-As-Prompt/issues/1)

### Get the tool

- [Repository](https://github.com/okdalto/ComfyUI-Video-As-Prompt)
- [Documentation](https://github.com/okdalto/ComfyUI-Video-As-Prompt/blob/cea9335b593420b3fbd1ac647624d1c60de4a889/README.md)

## Kition Film

Editing, captions & post-production · Video, animation & film · AI shot continuity and editable production timelines

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

A user supplies a two-matte reproduction on the macOS headless build 0.2.2026122601. Ripple deletion reportedly moved the image back while leaving a caption behind.

Scope: Test an alternate introduction while tracking where a caption should reappear.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/KitionAI/kition-film/blob/main/LICENSE)
- **Creative results · failed:** The independent two-matte test reports that caption timing fails to follow the picture on ripple deletion in the specified headless build. This is specific to that operation. [Source](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/audio.ts) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/model.ts) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/Cargo.toml) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/bindings/wasm/src/render.rs) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/panels/mixerModel.ts) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/guideModel.ts) [Source](https://github.com/KitionAI/kition-film/issues/14)
- **Reproducible setup · documented:** The documented headless CLI route can operate without the Kition desktop app. A comprehensive operating system support list is unconfirmed. Reproduction unconfirmed. [Source](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/Cargo.toml)
- **Maintenance and support · documented:** Revision dated 2026-12-25. A user supplies a two-matte reproduction on the macOS headless build 0.2.2026122601. Ripple deletion reportedly moved the image back while leaving a caption behind. [Source](https://github.com/KitionAI/kition-film/commit/7f42ef9a37150de99aa934b74511442362d3e91c) [Source](https://github.com/KitionAI/kition-film/issues/14)
- **Independent use · verified:** A user supplies a two-matte reproduction on the macOS headless build 0.2.2026122601. Ripple deletion reportedly moved the image back while leaving a caption behind. This supports first-hand use in the stated configuration only. [Source](https://github.com/KitionAI/kition-film/issues/14)
- **Models, services and costs · documented:** The MCP client and any hosted model have separate access and pricing terms. Review what the agent can read and write in the project folder. [Source](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/audio.ts) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/model.ts) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/Cargo.toml) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/bindings/wasm/src/render.rs) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/panels/mixerModel.ts) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/guideModel.ts)

A detailed report on the headless macOS build describes a caption remaining behind after an inserted lead-in was removed. Check synchronization before export. Source review only. We did not install or run it.

### How it uses AI

An MCP client can inspect and edit the same video timeline that a person sees, including titles, frame trims and keyframes. [Source](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/audio.ts) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/model.ts) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/Cargo.toml) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/bindings/wasm/src/render.rs) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/panels/mixerModel.ts) [Source](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/guideModel.ts)

### Introduction

An MCP client can inspect and edit the same video timeline that a person sees, including titles, frame trims and keyframes. [Source 1](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source 2](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/audio.ts) [Source 3](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/model.ts) [Source 4](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/Cargo.toml) [Source 5](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/bindings/wasm/src/render.rs) [Source 6](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/panels/mixerModel.ts) [Source 7](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/guideModel.ts)

### What it is good for

Test an alternate introduction while tracking where a caption should reappear. [Source 1](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source 2](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/audio.ts) [Source 3](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/model.ts) [Source 4](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/Cargo.toml) [Source 5](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/bindings/wasm/src/render.rs) [Source 6](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/panels/mixerModel.ts) [Source 7](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/guideModel.ts)

### Demo & examples

Suggested exercise, untested. Use two color cards with one caption and remove a short lead-in. Record the frame difference between caption and cut before and after. [Source 1](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source 2](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/audio.ts) [Source 3](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/model.ts) [Source 4](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/Cargo.toml) [Source 5](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/bindings/wasm/src/render.rs) [Source 6](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/panels/mixerModel.ts) [Source 7](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/guideModel.ts)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source 2](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/audio.ts) [Source 3](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/model.ts) [Source 4](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/Cargo.toml) [Source 5](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/bindings/wasm/src/render.rs) [Source 6](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/panels/mixerModel.ts) [Source 7](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/guideModel.ts)

1. For the command-line route use Node.js 20 or later and npm install -g @kition/cli.
2. Register the kition MCP command in the client with its workspace limited to a folder of copies.
### First project

Use a copy of cleared material. [Source 1](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source 2](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/audio.ts) [Source 3](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/model.ts) [Source 4](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/bindings/wasm/src/render.rs) [Source 5](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/panels/mixerModel.ts) [Source 6](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/guideModel.ts)

1. Inspect a .kfilm project with film_inspect and record a caption time before editing.
2. Request the edit, inspect again and use film_check. Compare the cue to the picture manually after a ripple trim.
### Hardware & software

Setup requirements [Source 1](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source 2](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/audio.ts) [Source 3](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/model.ts) [Source 4](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/Cargo.toml) [Source 5](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/bindings/wasm/src/render.rs) [Source 6](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/panels/mixerModel.ts) [Source 7](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/guideModel.ts)

- **Hardware:** No minimum memory or graphics specification is documented for this timeline test.
- **Software:** The documented headless CLI route can operate without the Kition desktop app. A comprehensive operating system support list is unconfirmed.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/KitionAI/kition-film/blob/main/LICENSE) [Source 2](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source 3](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/audio.ts) [Source 4](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/model.ts) [Source 5](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/Cargo.toml) [Source 6](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/bindings/wasm/src/render.rs) [Source 7](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/panels/mixerModel.ts) [Source 8](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/guideModel.ts)

- **Code:** Apache-2.0
- **Weights:** The MCP client and any hosted model have separate access and pricing terms. Review what the agent can read and write in the project folder.
- **Commercial:** Review notice, change and patent terms before distribution. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A user supplies a two-matte reproduction on the macOS headless build 0.2.2026122601. Ripple deletion reportedly moved the image back while leaving a caption behind. [Source 1](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source 2](https://github.com/KitionAI/kition-film/commit/7f42ef9a37150de99aa934b74511442362d3e91c) [Source 3](https://github.com/KitionAI/kition-film/issues/14)

### Limitations

A detailed report on the headless macOS build describes a caption remaining behind after an inserted lead-in was removed. Check synchronization before export. A user supplies a two-matte reproduction on the macOS headless build 0.2.2026122601. Ripple deletion reportedly moved the image back while leaving a caption behind. [Source 1](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md) [Source 2](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/audio.ts) [Source 3](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/model.ts) [Source 4](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/Cargo.toml) [Source 5](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/bindings/wasm/src/render.rs) [Source 6](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/panels/mixerModel.ts) [Source 7](https://github.com/KitionAI/kition-film/blob/7f42ef9a37150de99aa934b74511442362d3e91c/web/src/monitors/guideModel.ts) [Source 8](https://github.com/KitionAI/kition-film/issues/14)

### Get the tool

- [Repository](https://github.com/KitionAI/kition-film)
- [Documentation](https://github.com/KitionAI/kition-film/blob/a3fe4d67d186a8107f9930b3d2ab324619825833/README.md)

## Yvann Nodes for ComfyUI

Audio, music & voice · Motion capture & character animation · Lighting design from performance and music

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

A user describes a sampler data type mismatch during rendering. The discussion does not isolate the separator.

Scope: Animate brightness on drum hits without triggering on a sustained vocal line.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Reviewed the entire GPL-3.0 software license, including source and redistribution requirements, warranty and liability language and application appendix. Only formatting and links differ from the reference. [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/main/LICENCE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md)
- **Reproducible setup · documented:** The publisher describes ComfyUI on macOS, Windows and Linux. Extra nodes depend on the example graph. Reproduction unconfirmed. [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/pyproject.toml) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/requirements.txt)
- **Maintenance and support · documented:** Revision dated 2026-02-21. A user describes a sampler data type mismatch during rendering. The discussion does not isolate the separator. [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/releases/tag/v2.0) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/commit/b96238a9291c224becdd9f871444131f53689e7a) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/issues/42)
- **Independent use · documented:** A user describes a sampler data type mismatch during rendering. The discussion does not isolate the separator. This report concerns an attempt and leaves reproducibility on the current build open. [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/issues/42)
- **Models, services and costs · documented:** Model downloads and terms depend on the separator and visual graph. Verify rights in the recording. Provider charges for any extra service are unknown. [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioRemixer.py) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioAnalysis.py) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/pyproject.toml) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/requirements.txt) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/EditAudioWeights.py) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/utils/RepeatImageToCount.py) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioPeaksDetection.py)

A user reports a sampler data type mismatch. That concerns rendering and leaves the reliability of an entire animation workflow unconfirmed. Source review only. We did not install or run it.

### How it uses AI

Neural stem separation with Hybrid Demucs or OpenUnmix feeds an audio analysis graph that can drive visual changes. [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioRemixer.py) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioAnalysis.py) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/pyproject.toml) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/requirements.txt) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/EditAudioWeights.py) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/utils/RepeatImageToCount.py) [Source](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioPeaksDetection.py)

### Introduction

Neural stem separation with Hybrid Demucs or OpenUnmix feeds an audio analysis graph that can drive visual changes. [Source 1](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md) [Source 2](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioRemixer.py) [Source 3](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioAnalysis.py) [Source 4](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/pyproject.toml) [Source 5](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/requirements.txt) [Source 6](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/EditAudioWeights.py) [Source 7](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/utils/RepeatImageToCount.py) [Source 8](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioPeaksDetection.py)

### What it is good for

Animate brightness on drum hits without triggering on a sustained vocal line. [Source 1](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md) [Source 2](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioRemixer.py) [Source 3](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioAnalysis.py) [Source 4](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/pyproject.toml) [Source 5](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/requirements.txt) [Source 6](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/EditAudioWeights.py) [Source 7](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/utils/RepeatImageToCount.py) [Source 8](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioPeaksDetection.py)

### Demo & examples

Suggested exercise, untested. Use a percussion recording you made and compare the first visible change with each accented hit. [Source 1](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md) [Source 2](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioRemixer.py) [Source 3](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioAnalysis.py) [Source 4](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/pyproject.toml) [Source 5](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/requirements.txt) [Source 6](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/EditAudioWeights.py) [Source 7](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/utils/RepeatImageToCount.py) [Source 8](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioPeaksDetection.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md) [Source 2](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioRemixer.py) [Source 3](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioAnalysis.py) [Source 4](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/pyproject.toml) [Source 5](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/requirements.txt) [Source 6](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/EditAudioWeights.py) [Source 7](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/utils/RepeatImageToCount.py) [Source 8](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioPeaksDetection.py)

1. Use a supported ComfyUI installation and open a publisher example workflow.
2. Inspect the requested nodes before adding dependencies and supplying your own sound and visual inputs.
### First project

Use a copy of cleared material. [Source 1](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md) [Source 2](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioRemixer.py) [Source 3](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioAnalysis.py) [Source 4](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/EditAudioWeights.py) [Source 5](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/utils/RepeatImageToCount.py) [Source 6](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioPeaksDetection.py)

1. Use Load Audio Separation Model and connect the model to Audio Analysis. Choose the drum analysis mode and match the animation frame rate.
2. Compare the graph with full-mix analysis before mapping detected peaks to changes in the image.
### Hardware & software

Setup requirements [Source 1](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md) [Source 2](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioRemixer.py) [Source 3](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioAnalysis.py) [Source 4](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/pyproject.toml) [Source 5](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/requirements.txt) [Source 6](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/EditAudioWeights.py) [Source 7](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/utils/RepeatImageToCount.py) [Source 8](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioPeaksDetection.py)

- **Hardware:** No single GPU or memory minimum covers the separation and animation stages.
- **Software:** The publisher describes ComfyUI on macOS, Windows and Linux. Extra nodes depend on the example graph.
- **Platforms:** See the documented scope for macOS, Windows, Linux.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/main/LICENCE) [Source 2](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md) [Source 3](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioRemixer.py) [Source 4](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioAnalysis.py) [Source 5](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/pyproject.toml) [Source 6](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/requirements.txt) [Source 7](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/EditAudioWeights.py) [Source 8](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/utils/RepeatImageToCount.py) [Source 9](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioPeaksDetection.py)

- **Code:** GPL-3.0
- **Weights:** Model downloads and terms depend on the separator and visual graph. Verify rights in the recording. Provider charges for any extra service are unknown.
- **Commercial:** Check copyleft and corresponding source obligations when distributing the software or modified builds. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A user describes a sampler data type mismatch during rendering. The discussion does not isolate the separator. [Source 1](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md) [Source 2](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/releases/tag/v2.0) [Source 3](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/commit/b96238a9291c224becdd9f871444131f53689e7a) [Source 4](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/issues/42)

### Limitations

A user reports a sampler data type mismatch. That concerns rendering and leaves the reliability of an entire animation workflow unconfirmed. A user describes a sampler data type mismatch during rendering. The discussion does not isolate the separator. [Source 1](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md) [Source 2](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioRemixer.py) [Source 3](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioAnalysis.py) [Source 4](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/pyproject.toml) [Source 5](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/requirements.txt) [Source 6](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/EditAudioWeights.py) [Source 7](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/utils/RepeatImageToCount.py) [Source 8](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/nodes/audio/AudioPeaksDetection.py) [Source 9](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/issues/42)

### Get the tool

- [Repository](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes)
- [Documentation](https://github.com/yvann-ba/ComfyUI_Yvann-Nodes/blob/b96238a9291c224becdd9f871444131f53689e7a/README.md)

## AI Game Asset Generator

Games & production pipelines · Images & design

Adds setup, requirements and a first project to an earlier lead.

### Quality assessment: Quality unverified

The audio service is marked as a placeholder in the implementation. This assessment covers the image pipeline only.

Scope: Prepare variations of a small prop for a game inventory.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/khairo14/ai-game-asset-generator/blob/production/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md)
- **Reproducible setup · documented:** The reviewed route uses Python, FastAPI, PyTorch, Diffusers and a React and Vite interface. Operating system versions are unspecified. Reproduction unconfirmed. [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/schemas/generation.py) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/services/ai_service.py) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/frontend/src/pages/GeneratePage.tsx) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/models/generation_job.py) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/api/endpoints/generation.py)
- **Maintenance and support · documented:** Revision dated 2025-11-22. Ongoing support is unconfirmed. [Source](https://github.com/khairo14/ai-game-asset-generator/commit/d990b51d837d929b07a3cbdb376d57c55c7cab97)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Confirm the configured Stable Diffusion checkpoint, access terms and distribution rights. No fixed compute price is documented. [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/schemas/generation.py) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/services/ai_service.py) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/frontend/src/pages/GeneratePage.tsx) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/models/generation_job.py) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/api/endpoints/generation.py)

The audio service is marked as a placeholder in the implementation. This assessment covers the image pipeline only. Source review only. We did not install or run it.

### How it uses AI

The image service loads a Stable Diffusion pipeline to generate sprite and texture candidates from a description. [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/schemas/generation.py) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/services/ai_service.py) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/frontend/src/pages/GeneratePage.tsx) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/models/generation_job.py) [Source](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/api/endpoints/generation.py)

### Introduction

The image service loads a Stable Diffusion pipeline to generate sprite and texture candidates from a description. [Source 1](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md) [Source 2](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/schemas/generation.py) [Source 3](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/services/ai_service.py) [Source 4](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/frontend/src/pages/GeneratePage.tsx) [Source 5](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/models/generation_job.py) [Source 6](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/api/endpoints/generation.py)

### What it is good for

Prepare variations of a small prop for a game inventory. [Source 1](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md) [Source 2](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/schemas/generation.py) [Source 3](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/services/ai_service.py) [Source 4](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/frontend/src/pages/GeneratePage.tsx) [Source 5](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/models/generation_job.py) [Source 6](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/api/endpoints/generation.py)

### Demo & examples

Suggested exercise, untested. Make two silhouettes of a lantern, reduce them to the target icon size and check which one is legible on both light and dark menus. [Source 1](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md) [Source 2](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/schemas/generation.py) [Source 3](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/services/ai_service.py) [Source 4](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/frontend/src/pages/GeneratePage.tsx) [Source 5](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/models/generation_job.py) [Source 6](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/api/endpoints/generation.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md) [Source 2](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/schemas/generation.py) [Source 3](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/services/ai_service.py) [Source 4](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/frontend/src/pages/GeneratePage.tsx) [Source 5](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/models/generation_job.py) [Source 6](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/api/endpoints/generation.py)

1. In the backend environment install requirements with pip install -r requirements.txt and follow the FastAPI startup example using uvicorn app.main:app --reload.
2. In the frontend directory use npm install and npm run dev for the React interface.
### First project

Use a copy of cleared material. [Source 1](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md) [Source 2](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/schemas/generation.py) [Source 3](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/services/ai_service.py) [Source 4](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/frontend/src/pages/GeneratePage.tsx) [Source 5](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/models/generation_job.py) [Source 6](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/api/endpoints/generation.py)

1. Describe one item against a simple background. Keep the source prompt with the generated images.
2. Compare several variants at the actual in-game size before selecting one for cleanup.
### Hardware & software

Setup requirements [Source 1](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md) [Source 2](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/schemas/generation.py) [Source 3](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/services/ai_service.py) [Source 4](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/frontend/src/pages/GeneratePage.tsx) [Source 5](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/models/generation_job.py) [Source 6](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/api/endpoints/generation.py)

- **Hardware:** The publisher recommends an NVIDIA GPU. The image service also checks for a CPU route. Minimum RAM and VRAM are undocumented.
- **Software:** The reviewed route uses Python, FastAPI, PyTorch, Diffusers and a React and Vite interface. Operating system versions are unspecified.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/khairo14/ai-game-asset-generator/blob/production/LICENSE) [Source 2](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md) [Source 3](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/schemas/generation.py) [Source 4](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/services/ai_service.py) [Source 5](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/frontend/src/pages/GeneratePage.tsx) [Source 6](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/models/generation_job.py) [Source 7](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/api/endpoints/generation.py)

- **Code:** MIT
- **Weights:** Confirm the configured Stable Diffusion checkpoint, access terms and distribution rights. No fixed compute price is documented.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

The audio service is marked as a placeholder in the implementation. This assessment covers the image pipeline only. [Source 1](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md) [Source 2](https://github.com/khairo14/ai-game-asset-generator/commit/d990b51d837d929b07a3cbdb376d57c55c7cab97)

### Limitations

The audio service is marked as a placeholder in the implementation. This assessment covers the image pipeline only. [Source 1](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md) [Source 2](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/schemas/generation.py) [Source 3](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/services/ai_service.py) [Source 4](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/frontend/src/pages/GeneratePage.tsx) [Source 5](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/models/generation_job.py) [Source 6](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/backend/app/api/endpoints/generation.py)

### Get the tool

- [Repository](https://github.com/khairo14/ai-game-asset-generator)
- [Documentation](https://github.com/khairo14/ai-game-asset-generator/blob/d990b51d837d929b07a3cbdb376d57c55c7cab97/README.md)

## photodolly

Photography, restoration & color · Motion capture & character animation · Browser tools & web media

First detailed guide in this library.

### Quality assessment: Quality unverified

Hidden background detail is estimated. Thin branches and fine edges may stretch or reveal an incorrect fill at high strength.

Scope: Add a gentle camera move to a still portrait while keeping the subject frozen.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/monlex13/photodolly/blob/main/LICENSE) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/vendor/mp4-muxer-LICENSE.txt) [Source](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/monlex13/photodolly/blob/main/README.md)
- **Reproducible setup · documented:** The app uses ONNX Runtime Web. The author reports testing Chrome on a Mac. Other platforms need a browser capability check. Reproduction unconfirmed. [Source](https://github.com/monlex13/photodolly/blob/main/README.md) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/package.json)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/monlex13/photodolly/commit/82863001096fe9ff590f0677f84cda0d3dd691fe)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The author describes account-free local processing and identifies Apache-2.0 for Depth Anything V2 Small and MIT for MI-GAN. Check the specific model files. The bundled MP4 muxer has its own MIT notice. [Source](https://github.com/monlex13/photodolly/blob/main/README.md) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/models.js) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.js) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/package.json) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/moves.js) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.css) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/scene.js) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/vendor/mp4-muxer-LICENSE.txt) [Source](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

Hidden background detail is estimated. Thin branches and fine edges may stretch or reveal an incorrect fill at high strength. Source review only. We did not install or run it.

### How it uses AI

Depth Anything V2 Small estimates distance across a still image. MI-GAN fills background regions revealed when the virtual camera moves. [Source](https://github.com/monlex13/photodolly/blob/main/README.md) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/models.js) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.js) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/package.json) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/moves.js) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.css) [Source](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/scene.js) [Source](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

### Introduction

Depth Anything V2 Small estimates distance across a still image. MI-GAN fills background regions revealed when the virtual camera moves. [Source 1](https://github.com/monlex13/photodolly/blob/main/README.md) [Source 2](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/models.js) [Source 3](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.js) [Source 4](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/package.json) [Source 5](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/moves.js) [Source 6](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.css) [Source 7](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/scene.js) [Source 8](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

### What it is good for

Add a gentle camera move to a still portrait while keeping the subject frozen. [Source 1](https://github.com/monlex13/photodolly/blob/main/README.md) [Source 2](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/models.js) [Source 3](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.js) [Source 4](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/package.json) [Source 5](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/moves.js) [Source 6](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.css) [Source 7](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/scene.js) [Source 8](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

### Demo & examples

Suggested exercise, untested. Use a foreground railing and a distant wall. Compare two moves at 40 percent strength and inspect the gaps between rails frame by frame. [Source 1](https://github.com/monlex13/photodolly/blob/main/README.md) [Source 2](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/models.js) [Source 3](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.js) [Source 4](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/package.json) [Source 5](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/moves.js) [Source 6](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.css) [Source 7](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/scene.js) [Source 8](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/monlex13/photodolly/blob/main/README.md) [Source 2](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/models.js) [Source 3](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.js) [Source 4](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/package.json) [Source 5](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/moves.js) [Source 6](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.css) [Source 7](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/scene.js) [Source 8](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

1. Open the project's browser app in a WebGL 2 and WebCodecs capable browser.
2. Choose a photo with a clear gap between the subject and background and let the first model downloads finish.
### First project

Use a copy of cleared material. [Source 1](https://github.com/monlex13/photodolly/blob/main/README.md) [Source 2](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/models.js) [Source 3](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.js) [Source 4](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/moves.js) [Source 5](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.css) [Source 6](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/scene.js) [Source 7](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

1. Compare Push in and Orbit at low strength. Watch the outline of the subject, especially any hair or glass.
2. Select the target aspect ratio, then download the four-second, 30 fps MP4.
### Hardware & software

Setup requirements [Source 1](https://github.com/monlex13/photodolly/blob/main/README.md) [Source 2](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/models.js) [Source 3](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.js) [Source 4](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/package.json) [Source 5](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/moves.js) [Source 6](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.css) [Source 7](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/scene.js) [Source 8](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

- **Hardware:** Two models download about 47 or 55 MB depending on the graphics hardware. No minimum RAM or VRAM is given.
- **Software:** The app uses ONNX Runtime Web. The author reports testing Chrome on a Mac. Other platforms need a browser capability check.
- **Platforms:** See the documented scope for Browser.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/monlex13/photodolly/blob/main/LICENSE) [Source 2](https://github.com/monlex13/photodolly/blob/main/README.md) [Source 3](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/models.js) [Source 4](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.js) [Source 5](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/package.json) [Source 6](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/moves.js) [Source 7](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.css) [Source 8](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/scene.js) [Source 9](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/vendor/mp4-muxer-LICENSE.txt) [Source 10](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

- **Code:** MIT
- **Weights:** The author describes account-free local processing and identifies Apache-2.0 for Depth Anything V2 Small and MIT for MI-GAN. Check the specific model files. The bundled MP4 muxer has its own MIT notice.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

Hidden background detail is estimated. Thin branches and fine edges may stretch or reveal an incorrect fill at high strength. [Source 1](https://github.com/monlex13/photodolly/blob/main/README.md) [Source 2](https://github.com/monlex13/photodolly/commit/82863001096fe9ff590f0677f84cda0d3dd691fe)

### Limitations

Hidden background detail is estimated. Thin branches and fine edges may stretch or reveal an incorrect fill at high strength. [Source 1](https://github.com/monlex13/photodolly/blob/main/README.md) [Source 2](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/models.js) [Source 3](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.js) [Source 4](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/package.json) [Source 5](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/moves.js) [Source 6](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/page.css) [Source 7](https://github.com/monlex13/photodolly/blob/82863001096fe9ff590f0677f84cda0d3dd691fe/scene.js) [Source 8](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

### Get the tool

- [Repository](https://github.com/monlex13/photodolly)
- [Documentation](https://github.com/monlex13/photodolly/blob/main/README.md)

## PhotoCull

Local photo selection and contact sheets · Photography, restoration & color

First detailed guide in this library.

### Quality assessment: Quality unverified

The viewer can move and delete files. Work on copies and keep editorial decisions with the photographer.

Scope: Choose a short sequence from a travel shoot while retaining a record of why each frame was kept.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Linger0/PhotoCull/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/Linger0/PhotoCull/blob/main/README.md)
- **Reproducible setup · documented:** macOS 13 or newer, a native viewer and an agent able to inspect pictures and use local commands. Reproduction unconfirmed. [Source](https://github.com/Linger0/PhotoCull/blob/main/README.md) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/README.md) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/.agents/skills/portrait-photo-cull-retouch/references/file-tools.md)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/Linger0/PhotoCull/releases/tag/v1.4.0) [Source](https://github.com/Linger0/PhotoCull/commit/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The agent determines processing location, pricing and image handling. Check whether contact sheets or full images will leave the device before using client work. [Source](https://github.com/Linger0/PhotoCull/blob/main/README.md) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Packaging/render-app-icon.swift) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCullCore/PhotoImage.swift) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Package.swift) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCull/SidePanel.swift) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/README.md) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/.agents/skills/portrait-photo-cull-retouch/references/file-tools.md)

The viewer can move and delete files. Work on copies and keep editorial decisions with the photographer. Source review only. We did not install or run it.

### How it uses AI

An image-capable agent reviews individual photos and groups similar compositions. The native Mac viewer exposes selection reasons and burst alternatives. [Source](https://github.com/Linger0/PhotoCull/blob/main/README.md) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Packaging/render-app-icon.swift) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCullCore/PhotoImage.swift) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Package.swift) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCull/SidePanel.swift) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/README.md) [Source](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/.agents/skills/portrait-photo-cull-retouch/references/file-tools.md)

### Introduction

An image-capable agent reviews individual photos and groups similar compositions. The native Mac viewer exposes selection reasons and burst alternatives. [Source 1](https://github.com/Linger0/PhotoCull/blob/main/README.md) [Source 2](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Packaging/render-app-icon.swift) [Source 3](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCullCore/PhotoImage.swift) [Source 4](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Package.swift) [Source 5](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCull/SidePanel.swift) [Source 6](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/README.md) [Source 7](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/.agents/skills/portrait-photo-cull-retouch/references/file-tools.md)

### What it is good for

Choose a short sequence from a travel shoot while retaining a record of why each frame was kept. [Source 1](https://github.com/Linger0/PhotoCull/blob/main/README.md) [Source 2](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Packaging/render-app-icon.swift) [Source 3](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCullCore/PhotoImage.swift) [Source 4](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Package.swift) [Source 5](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCull/SidePanel.swift) [Source 6](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/README.md) [Source 7](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/.agents/skills/portrait-photo-cull-retouch/references/file-tools.md)

### Demo & examples

Suggested exercise, untested. Give the agent two similar smiles and a transitional gesture. Check if the omitted gesture strengthens the sequence. [Source 1](https://github.com/Linger0/PhotoCull/blob/main/README.md) [Source 2](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Packaging/render-app-icon.swift) [Source 3](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCullCore/PhotoImage.swift) [Source 4](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Package.swift) [Source 5](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCull/SidePanel.swift) [Source 6](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/README.md) [Source 7](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/.agents/skills/portrait-photo-cull-retouch/references/file-tools.md)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/Linger0/PhotoCull/blob/main/README.md) [Source 2](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Packaging/render-app-icon.swift) [Source 3](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCullCore/PhotoImage.swift) [Source 4](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Package.swift) [Source 5](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCull/SidePanel.swift) [Source 6](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/README.md) [Source 7](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/.agents/skills/portrait-photo-cull-retouch/references/file-tools.md)

1. Download the release, unpack it and move the application to Applications.
2. Review the portrait-photo-cull-retouch integration and connect an image-capable agent with command access limited to a working copy.
### First project

Use a copy of cleared material. [Source 1](https://github.com/Linger0/PhotoCull/blob/main/README.md) [Source 2](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Packaging/render-app-icon.swift) [Source 3](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCullCore/PhotoImage.swift) [Source 4](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Package.swift) [Source 5](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCull/SidePanel.swift) [Source 6](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/README.md) [Source 7](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/.agents/skills/portrait-photo-cull-retouch/references/file-tools.md)

1. Provide the folder and desired number of candidates and selects. Open the same folder in the viewer.
2. Compare grouped alternatives in the bottom strip and inspect the reasons in the right panel before confirming a selection.
### Hardware & software

Setup requirements [Source 1](https://github.com/Linger0/PhotoCull/blob/main/README.md) [Source 2](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Packaging/render-app-icon.swift) [Source 3](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCullCore/PhotoImage.swift) [Source 4](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Package.swift) [Source 5](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCull/SidePanel.swift) [Source 6](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/README.md) [Source 7](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/.agents/skills/portrait-photo-cull-retouch/references/file-tools.md)

- **Hardware:** An Apple silicon Mac is specified. Minimum RAM, GPU memory and free space are undocumented.
- **Software:** macOS 13 or newer, a native viewer and an agent able to inspect pictures and use local commands.
- **Platforms:** See the documented scope for macOS.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/Linger0/PhotoCull/blob/main/LICENSE) [Source 2](https://github.com/Linger0/PhotoCull/blob/main/README.md) [Source 3](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Packaging/render-app-icon.swift) [Source 4](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCullCore/PhotoImage.swift) [Source 5](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Package.swift) [Source 6](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCull/SidePanel.swift) [Source 7](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/README.md) [Source 8](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/.agents/skills/portrait-photo-cull-retouch/references/file-tools.md)

- **Code:** MIT
- **Weights:** The agent determines processing location, pricing and image handling. Check whether contact sheets or full images will leave the device before using client work.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Total cost is unknown. Budget for hardware, hosting and rights.

### Why it merits attention

The viewer can move and delete files. Work on copies and keep editorial decisions with the photographer. [Source 1](https://github.com/Linger0/PhotoCull/blob/main/README.md) [Source 2](https://github.com/Linger0/PhotoCull/releases/tag/v1.4.0) [Source 3](https://github.com/Linger0/PhotoCull/commit/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d)

### Limitations

The viewer can move and delete files. Work on copies and keep editorial decisions with the photographer. [Source 1](https://github.com/Linger0/PhotoCull/blob/main/README.md) [Source 2](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Packaging/render-app-icon.swift) [Source 3](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCullCore/PhotoImage.swift) [Source 4](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Package.swift) [Source 5](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/Sources/PhotoCull/SidePanel.swift) [Source 6](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/PhotoCull/README.md) [Source 7](https://github.com/Linger0/PhotoCull/blob/2f0ebe4d7c77d4778f4db7d5898edd2bf694c17d/.agents/skills/portrait-photo-cull-retouch/references/file-tools.md)

### Get the tool

- [Repository](https://github.com/Linger0/PhotoCull)
- [Documentation](https://github.com/Linger0/PhotoCull/blob/main/README.md)

## SRT Studio

Video, animation & film · Accessible media & assistive creation · Browser tools & web media

First detailed guide in this library.

### Quality assessment: Quality unverified

The largest model has stricter GPU requirements. Check that Max can start on the target machine before scheduling a batch.

Scope: Create a timed transcript and an editable caption file for an audio essay.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/clankclankclankclank/SRTstudio/blob/main/LICENSE) [Source](https://huggingface.co/openai/whisper-small)
- **Creative results · documented:** The project includes a sample audio workflow with timestamp playback. Accuracy on independent recordings is unconfirmed. [Source](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/srt_studio.py) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/prepare_offline.py) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/requirements.txt) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/scripts/build_release.py) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Prepare-Offline.cmd) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Start-SRT-Studio.cmd) [Source](https://huggingface.co/openai/whisper-small)
- **Reproducible setup · documented:** The browser route uses Transformers.js. A separate Windows edition supports NVIDIA CUDA. The web edition does not specify an operating system minimum. Reproduction unconfirmed. [Source](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/requirements.txt) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/scripts/build_release.py) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Start-SRT-Studio.cmd)
- **Maintenance and support · documented:** Revision dated 2026-12-15. Ongoing support is unconfirmed. [Source](https://github.com/clankclankclankclank/SRTstudio/releases/tag/v0.1.0) [Source](https://github.com/clankclankclankclank/SRTstudio/commit/30491aa1e6a97aa838fdd353c9c4654cbf8417c2)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The project describes on-device decoding and inference. Review the terms of the selected Whisper build. There is no documented per-minute fee for browser transcription. [Source](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/srt_studio.py) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/prepare_offline.py) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/requirements.txt) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/scripts/build_release.py) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Prepare-Offline.cmd) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Start-SRT-Studio.cmd) [Source](https://huggingface.co/openai/whisper-small)

The largest model has stricter GPU requirements. Check that Max can start on the target machine before scheduling a batch. Source review only. We did not install or run it.

### How it uses AI

Local Whisper transcription creates cues that can be replayed from their timestamps and corrected in a subtitle editor. [Source](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/srt_studio.py) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/prepare_offline.py) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/requirements.txt) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/scripts/build_release.py) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Prepare-Offline.cmd) [Source](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Start-SRT-Studio.cmd) [Source](https://huggingface.co/openai/whisper-small)

### Introduction

Local Whisper transcription creates cues that can be replayed from their timestamps and corrected in a subtitle editor. [Source 1](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source 2](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/srt_studio.py) [Source 3](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/prepare_offline.py) [Source 4](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/requirements.txt) [Source 5](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/scripts/build_release.py) [Source 6](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Prepare-Offline.cmd) [Source 7](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Start-SRT-Studio.cmd) [Source 8](https://huggingface.co/openai/whisper-small)

### What it is good for

Create a timed transcript and an editable caption file for an audio essay. [Source 1](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source 2](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/srt_studio.py) [Source 3](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/prepare_offline.py) [Source 4](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/requirements.txt) [Source 5](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/scripts/build_release.py) [Source 6](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Prepare-Offline.cmd) [Source 7](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Start-SRT-Studio.cmd) [Source 8](https://huggingface.co/openai/whisper-small)

### Demo & examples

Suggested exercise, untested. Compare a whispered opening against a louder sentence in Quick and Accurate modes and mark incorrect cue boundaries. [Source 1](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source 2](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/srt_studio.py) [Source 3](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/prepare_offline.py) [Source 4](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/requirements.txt) [Source 5](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/scripts/build_release.py) [Source 6](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Prepare-Offline.cmd) [Source 7](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Start-SRT-Studio.cmd) [Source 8](https://huggingface.co/openai/whisper-small)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source 2](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/srt_studio.py) [Source 3](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/prepare_offline.py) [Source 4](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/requirements.txt) [Source 5](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/scripts/build_release.py) [Source 6](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Prepare-Offline.cmd) [Source 7](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Start-SRT-Studio.cmd) [Source 8](https://huggingface.co/openai/whisper-small)

1. Open the publisher's browser edition and select Try sample audio.
2. Allow the runtime and selected weights to download before planning an offline session.
### First project

Use a copy of cleared material. [Source 1](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source 2](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/srt_studio.py) [Source 3](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/prepare_offline.py) [Source 4](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/scripts/build_release.py) [Source 5](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Prepare-Offline.cmd) [Source 6](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Start-SRT-Studio.cmd) [Source 7](https://huggingface.co/openai/whisper-small)

1. Choose Quick or Accurate, select Transcribe and click a timestamp to replay the cue.
2. Correct timing or words as needed and save an SRT, WebVTT or text file. Batch ZIP collects multiple finished files.
### Hardware & software

Setup requirements [Source 1](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source 2](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/srt_studio.py) [Source 3](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/prepare_offline.py) [Source 4](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/requirements.txt) [Source 5](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/scripts/build_release.py) [Source 6](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Prepare-Offline.cmd) [Source 7](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Start-SRT-Studio.cmd) [Source 8](https://huggingface.co/openai/whisper-small)

- **Hardware:** The default Accurate mode downloads about 255 MB. Max needs WebGPU with FP16 and about 570 MB for its model. Minimum device RAM is unspecified.
- **Software:** The browser route uses Transformers.js. A separate Windows edition supports NVIDIA CUDA. The web edition does not specify an operating system minimum.
- **Platforms:** See the documented scope for Windows, Browser.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/clankclankclankclank/SRTstudio/blob/main/LICENSE) [Source 2](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source 3](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/srt_studio.py) [Source 4](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/prepare_offline.py) [Source 5](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/requirements.txt) [Source 6](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/scripts/build_release.py) [Source 7](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Prepare-Offline.cmd) [Source 8](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Start-SRT-Studio.cmd) [Source 9](https://huggingface.co/openai/whisper-small)

- **Code:** MIT
- **Weights:** The project describes on-device decoding and inference. Review the terms of the selected Whisper build. There is no documented per-minute fee for browser transcription.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

The largest model has stricter GPU requirements. Check that Max can start on the target machine before scheduling a batch. [Source 1](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source 2](https://github.com/clankclankclankclank/SRTstudio/releases/tag/v0.1.0) [Source 3](https://github.com/clankclankclankclank/SRTstudio/commit/30491aa1e6a97aa838fdd353c9c4654cbf8417c2)

### Limitations

The largest model has stricter GPU requirements. Check that Max can start on the target machine before scheduling a batch. [Source 1](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md) [Source 2](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/srt_studio.py) [Source 3](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/prepare_offline.py) [Source 4](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/requirements.txt) [Source 5](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/scripts/build_release.py) [Source 6](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Prepare-Offline.cmd) [Source 7](https://github.com/clankclankclankclank/SRTstudio/blob/30491aa1e6a97aa838fdd353c9c4654cbf8417c2/packaging/windows/Start-SRT-Studio.cmd) [Source 8](https://huggingface.co/openai/whisper-small)

### Get the tool

- [Repository](https://github.com/clankclankclankclank/SRTstudio)
- [Documentation](https://github.com/clankclankclankclank/SRTstudio/blob/main/README.md)

## WhispScribe

Mobile, edge & on-device creation · Audio, music & voice · Oral history and underrepresented-language media

First detailed guide in this library.

### Quality assessment: Quality unverified

A larger transcription model can be slow without WebGPU. The sharing workflow depends on the installed web app being recognized by the phone.

Scope: Make a searchable first transcript of a contributor's spoken note with their permission.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/KitschCodes/whispscribe/blob/main/LICENSE) [Source](https://huggingface.co/openai/whisper-small)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/KitschCodes/whispscribe/blob/main/README.md)
- **Reproducible setup · documented:** The documented sharing path uses Android, Chrome, a progressive web app and Transformers.js. Other share targets are unconfirmed. Reproduction unconfirmed. [Source](https://github.com/KitschCodes/whispscribe/blob/main/README.md) [Source](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/sw.js) [Source](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/app.js) [Source](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/worker.js) [Source](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/index.html) [Source](https://huggingface.co/openai/whisper-small)
- **Maintenance and support · documented:** Revision dated 2026-12-09. Ongoing support is unconfirmed. [Source](https://github.com/KitschCodes/whispscribe/commit/0812a472b82cfb0ccc839ab88902b543934beb83)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The default Whisper Small download comes from Hugging Face. Confirm model terms. A separate optional remote engine changes where recordings go and may incur costs. [Source](https://github.com/KitschCodes/whispscribe/blob/main/README.md) [Source](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/sw.js) [Source](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/app.js) [Source](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/worker.js) [Source](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/index.html) [Source](https://huggingface.co/openai/whisper-small)

A larger transcription model can be slow without WebGPU. The sharing workflow depends on the installed web app being recognized by the phone. Source review only. We did not install or run it.

### How it uses AI

Whisper running in the browser turns a shared WhatsApp voice note into text on Android. [Source](https://github.com/KitschCodes/whispscribe/blob/main/README.md) [Source](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/sw.js) [Source](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/app.js) [Source](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/worker.js) [Source](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/index.html) [Source](https://huggingface.co/openai/whisper-small)

### Introduction

Whisper running in the browser turns a shared WhatsApp voice note into text on Android. [Source 1](https://github.com/KitschCodes/whispscribe/blob/main/README.md) [Source 2](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/sw.js) [Source 3](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/app.js) [Source 4](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/worker.js) [Source 5](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/index.html) [Source 6](https://huggingface.co/openai/whisper-small)

### What it is good for

Make a searchable first transcript of a contributor's spoken note with their permission. [Source 1](https://github.com/KitschCodes/whispscribe/blob/main/README.md) [Source 2](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/sw.js) [Source 3](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/app.js) [Source 4](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/worker.js) [Source 5](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/index.html) [Source 6](https://huggingface.co/openai/whisper-small)

### Demo & examples

Suggested exercise, untested. Test a consented ten-second note offline and verify that the speaker's name survives transcription before indexing it. [Source 1](https://github.com/KitschCodes/whispscribe/blob/main/README.md) [Source 2](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/sw.js) [Source 3](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/app.js) [Source 4](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/worker.js) [Source 5](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/index.html) [Source 6](https://huggingface.co/openai/whisper-small)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/KitschCodes/whispscribe/blob/main/README.md) [Source 2](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/sw.js) [Source 3](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/app.js) [Source 4](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/worker.js) [Source 5](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/index.html) [Source 6](https://huggingface.co/openai/whisper-small)

1. Publish the project folder to an HTTPS static host and open it in Chrome on Android.
2. Install the web app from the browser menu. Download the model in settings before going offline.
### First project

Use a copy of cleared material. [Source 1](https://github.com/KitschCodes/whispscribe/blob/main/README.md) [Source 2](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/sw.js) [Source 3](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/app.js) [Source 4](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/worker.js) [Source 5](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/index.html) [Source 6](https://huggingface.co/openai/whisper-small)

1. In WhatsApp press and hold a voice message and share it to WhispScribe.
2. Keep the local engine selected. Check names, dialect words and pauses against the recording.
### Hardware & software

Setup requirements [Source 1](https://github.com/KitschCodes/whispscribe/blob/main/README.md) [Source 2](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/sw.js) [Source 3](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/app.js) [Source 4](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/worker.js) [Source 5](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/index.html) [Source 6](https://huggingface.co/openai/whisper-small)

- **Hardware:** The local engine selects WebGPU when available and falls back to WebAssembly. No RAM or storage minimum is given.
- **Software:** The documented sharing path uses Android, Chrome, a progressive web app and Transformers.js. Other share targets are unconfirmed.
- **Platforms:** See the documented scope for Android, Browser.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/KitschCodes/whispscribe/blob/main/LICENSE) [Source 2](https://github.com/KitschCodes/whispscribe/blob/main/README.md) [Source 3](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/sw.js) [Source 4](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/app.js) [Source 5](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/worker.js) [Source 6](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/index.html) [Source 7](https://huggingface.co/openai/whisper-small)

- **Code:** MIT
- **Weights:** The default Whisper Small download comes from Hugging Face. Confirm model terms. A separate optional remote engine changes where recordings go and may incur costs.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

A larger transcription model can be slow without WebGPU. The sharing workflow depends on the installed web app being recognized by the phone. [Source 1](https://github.com/KitschCodes/whispscribe/blob/main/README.md) [Source 2](https://github.com/KitschCodes/whispscribe/commit/0812a472b82cfb0ccc839ab88902b543934beb83)

### Limitations

A larger transcription model can be slow without WebGPU. The sharing workflow depends on the installed web app being recognized by the phone. [Source 1](https://github.com/KitschCodes/whispscribe/blob/main/README.md) [Source 2](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/sw.js) [Source 3](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/app.js) [Source 4](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/worker.js) [Source 5](https://github.com/KitschCodes/whispscribe/blob/0812a472b82cfb0ccc839ab88902b543934beb83/index.html) [Source 6](https://huggingface.co/openai/whisper-small)

### Get the tool

- [Repository](https://github.com/KitschCodes/whispscribe)
- [Documentation](https://github.com/KitschCodes/whispscribe/blob/main/README.md)

## Memorial QR Toolkit

Mobile, edge & on-device creation · Photography, restoration & color · Creative publishing & presentation

First detailed guide in this library.

### Quality assessment: Quality unverified

The publisher's source validation does not establish native performance. Pose, lighting or a missing module can lead to a fallback code.

Scope: Check whether a portrait remains centered and a code remains readable on a small remembrance card.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/THIRD_PARTY_NOTICES.md) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo-crypto/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo-file-system/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo-image-manipulator/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo-modules-core/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/jsqr/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/minimatch/LICENSE.md) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/qrcode/license) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/react-native/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/react/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/shopify-react-native-skia/LICENSE.md) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/types-qrcode/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/types-react/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/typescript/LICENSE.txt)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md)
- **Reproducible setup · documented:** The component targets React Native and Expo. The iOS deployment target is at least 16.4. Android SDK levels depend on the host and ML Kit. Reproduction unconfirmed. [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/package.json) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/VALIDATION.md)
- **Maintenance and support · documented:** Revision dated 2026-11-26. Ongoing support is unconfirmed. [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/commit/2db44696751f4a17b8040b5c3847973068138b9f)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Google ML Kit has separate terms and may send metrics. Review device caching, diagnostics and consent. No universal service price is established. [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/renderer.native.ts) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/THIRD_PARTY_NOTICES.md) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo-crypto/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo-file-system/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo-image-manipulator/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo-modules-core/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/jsqr/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/minimatch/LICENSE.md) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/qrcode/license) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/react-native/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/react/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/shopify-react-native-skia/LICENSE.md) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/types-qrcode/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/types-react/LICENSE) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/typescript/LICENSE.txt) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/face-detector.native.ts) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/package.json) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/ios/MemorialEverFaceDetectionModule.swift) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/android/src/main/java/com/memorialever/facedetection/MemorialEverFaceDetectionModule.kt) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/index.ts) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/VALIDATION.md) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/examples/PortraitQr.tsx)

The publisher's source validation does not establish native performance. Pose, lighting or a missing module can lead to a fallback code. Source review only. We did not install or run it.

### How it uses AI

Google ML Kit detects the location of a face to align a portrait within a QR design. The QR renderer composes the final visual. [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/renderer.native.ts) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/face-detector.native.ts) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/package.json) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/ios/MemorialEverFaceDetectionModule.swift) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/android/src/main/java/com/memorialever/facedetection/MemorialEverFaceDetectionModule.kt) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/index.ts) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/VALIDATION.md) [Source](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/examples/PortraitQr.tsx)

### Introduction

Google ML Kit detects the location of a face to align a portrait within a QR design. The QR renderer composes the final visual. [Source 1](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md) [Source 2](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/renderer.native.ts) [Source 3](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/face-detector.native.ts) [Source 4](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/package.json) [Source 5](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/ios/MemorialEverFaceDetectionModule.swift) [Source 6](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/android/src/main/java/com/memorialever/facedetection/MemorialEverFaceDetectionModule.kt) [Source 7](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/index.ts) [Source 8](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/VALIDATION.md) [Source 9](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/examples/PortraitQr.tsx)

### What it is good for

Check whether a portrait remains centered and a code remains readable on a small remembrance card. [Source 1](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md) [Source 2](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/renderer.native.ts) [Source 3](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/face-detector.native.ts) [Source 4](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/package.json) [Source 5](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/ios/MemorialEverFaceDetectionModule.swift) [Source 6](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/android/src/main/java/com/memorialever/facedetection/MemorialEverFaceDetectionModule.kt) [Source 7](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/index.ts) [Source 8](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/VALIDATION.md) [Source 9](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/examples/PortraitQr.tsx)

### Demo & examples

Suggested exercise, untested. Use your own portrait off center in the frame. Print two sizes, verify the link and compare how each layout crops the face. [Source 1](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md) [Source 2](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/renderer.native.ts) [Source 3](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/face-detector.native.ts) [Source 4](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/package.json) [Source 5](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/ios/MemorialEverFaceDetectionModule.swift) [Source 6](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/android/src/main/java/com/memorialever/facedetection/MemorialEverFaceDetectionModule.kt) [Source 7](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/index.ts) [Source 8](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/VALIDATION.md) [Source 9](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/examples/PortraitQr.tsx)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md) [Source 2](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/renderer.native.ts) [Source 3](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/face-detector.native.ts) [Source 4](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/package.json) [Source 5](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/ios/MemorialEverFaceDetectionModule.swift) [Source 6](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/android/src/main/java/com/memorialever/facedetection/MemorialEverFaceDetectionModule.kt) [Source 7](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/index.ts) [Source 8](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/VALIDATION.md) [Source 9](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/examples/PortraitQr.tsx)

1. Use the source integration guide with an existing Expo native application. Install the documented dependencies and include the custom face detection module.
2. Make a native development build with npx expo run:android or use npx expo run:ios on a Mac with Xcode. Expo Go cannot load the module.
### First project

Use a copy of cleared material. [Source 1](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md) [Source 2](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/renderer.native.ts) [Source 3](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/face-detector.native.ts) [Source 4](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/ios/MemorialEverFaceDetectionModule.swift) [Source 5](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/android/src/main/java/com/memorialever/facedetection/MemorialEverFaceDetectionModule.kt) [Source 6](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/index.ts) [Source 7](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/VALIDATION.md) [Source 8](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/examples/PortraitQr.tsx)

1. Use the PortraitQr example to load a permitted portrait and compose the image.
2. Distinguish a fallback plain code from a portrait result and test decoding independently at the intended physical size.
### Hardware & software

Setup requirements [Source 1](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md) [Source 2](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/renderer.native.ts) [Source 3](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/face-detector.native.ts) [Source 4](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/package.json) [Source 5](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/ios/MemorialEverFaceDetectionModule.swift) [Source 6](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/android/src/main/java/com/memorialever/facedetection/MemorialEverFaceDetectionModule.kt) [Source 7](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/index.ts) [Source 8](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/VALIDATION.md) [Source 9](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/examples/PortraitQr.tsx)

- **Hardware:** A compatible device and native build environment are needed. No memory or camera resolution minimum is specified.
- **Software:** The component targets React Native and Expo. The iOS deployment target is at least 16.4. Android SDK levels depend on the host and ML Kit.
- **Platforms:** See the documented scope for Android, iOS.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/LICENSE) [Source 2](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md) [Source 3](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/renderer.native.ts) [Source 4](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/THIRD_PARTY_NOTICES.md) [Source 5](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/LICENSE) [Source 6](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo-crypto/LICENSE) [Source 7](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo-file-system/LICENSE) [Source 8](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo-image-manipulator/LICENSE) [Source 9](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo-modules-core/LICENSE) [Source 10](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/expo/LICENSE) [Source 11](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/jsqr/LICENSE) [Source 12](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/minimatch/LICENSE.md) [Source 13](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/qrcode/license) [Source 14](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/react-native/LICENSE) [Source 15](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/react/LICENSE) [Source 16](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/shopify-react-native-skia/LICENSE.md) [Source 17](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/types-qrcode/LICENSE) [Source 18](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/types-react/LICENSE) [Source 19](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/third-party-licenses/typescript/LICENSE.txt) [Source 20](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/face-detector.native.ts) [Source 21](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/package.json) [Source 22](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/ios/MemorialEverFaceDetectionModule.swift) [Source 23](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/android/src/main/java/com/memorialever/facedetection/MemorialEverFaceDetectionModule.kt) [Source 24](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/index.ts) [Source 25](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/VALIDATION.md) [Source 26](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/examples/PortraitQr.tsx)

- **Code:** MIT
- **Weights:** Google ML Kit has separate terms and may send metrics. Review device caching, diagnostics and consent. No universal service price is established.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

The publisher's source validation does not establish native performance. Pose, lighting or a missing module can lead to a fallback code. [Source 1](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md) [Source 2](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/commit/2db44696751f4a17b8040b5c3847973068138b9f)

### Limitations

The publisher's source validation does not establish native performance. Pose, lighting or a missing module can lead to a fallback code. [Source 1](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md) [Source 2](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/renderer.native.ts) [Source 3](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/src/face-detector.native.ts) [Source 4](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/package.json) [Source 5](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/ios/MemorialEverFaceDetectionModule.swift) [Source 6](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/android/src/main/java/com/memorialever/facedetection/MemorialEverFaceDetectionModule.kt) [Source 7](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/modules/memorialever-face-detection/index.ts) [Source 8](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/VALIDATION.md) [Source 9](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/2db44696751f4a17b8040b5c3847973068138b9f/examples/PortraitQr.tsx)

### Get the tool

- [Repository](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit)
- [Documentation](https://github.com/Hatirasinamezarqr/memorial-qr-toolkit/blob/main/README.md)

## Vesper

Video, animation & film · Editing, captions & post-production · Archives, media restoration & collections

First detailed guide in this library.

### Quality assessment: Experimental

The publisher explicitly describes the desktop application as an early, incomplete implementation. Check playback, audio and export stability on a short copy.

Scope: Judge whether enlarging low-resolution archival footage preserves marks that matter to the edit.

Evidence checked: 2026-12-26. No local execution implied.

Why Experimental: The publisher explicitly describes the desktop application as an early, incomplete implementation. Check playback, audio and export stability on a short copy. https://github.com/lalusaud/vesper/blob/main/README.md https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/model_catalog.py https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/app.py https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/package.json https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/pyproject.toml https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/models.css https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/index.html https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/App.tsx https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/backends.py https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/pipeline.py

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/lalusaud/vesper/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/lalusaud/vesper/blob/main/README.md)
- **Reproducible setup · documented:** The README describes Windows, macOS and Linux with Electron, React, a Python service and FFmpeg. Backend support varies by platform. Reproduction unconfirmed. [Source](https://github.com/lalusaud/vesper/blob/main/README.md) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/package.json) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/pyproject.toml)
- **Maintenance and support · documented:** Revision dated 2026-12-18. Ongoing support is unconfirmed. [Source](https://github.com/lalusaud/vesper/releases/tag/v0.2.0) [Source](https://github.com/lalusaud/vesper/commit/297e09c6915564c36bc2a8a20506542c9610cf8c)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** The first job can fetch source, packages and model files. Check the upstream Real-ESRGAN and SeedVR2 terms separately and account for local compute. [Source](https://github.com/lalusaud/vesper/blob/main/README.md) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/model_catalog.py) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/app.py) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/package.json) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/pyproject.toml) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/models.css) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/index.html) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/App.tsx) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/backends.py) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/pipeline.py)

The publisher explicitly describes the desktop application as an early, incomplete implementation. Check playback, audio and export stability on a short copy. Source review only. We did not install or run it.

### How it uses AI

Real-ESRGAN enlarges video frames. The desktop workflow also offers a SeedVR2 restoration route and comparison controls. [Source](https://github.com/lalusaud/vesper/blob/main/README.md) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/model_catalog.py) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/app.py) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/package.json) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/pyproject.toml) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/models.css) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/index.html) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/App.tsx) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/backends.py) [Source](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/pipeline.py)

### Introduction

Real-ESRGAN enlarges video frames. The desktop workflow also offers a SeedVR2 restoration route and comparison controls. [Source 1](https://github.com/lalusaud/vesper/blob/main/README.md) [Source 2](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/model_catalog.py) [Source 3](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/app.py) [Source 4](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/package.json) [Source 5](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/pyproject.toml) [Source 6](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/models.css) [Source 7](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/index.html) [Source 8](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/App.tsx) [Source 9](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/backends.py) [Source 10](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/pipeline.py)

### What it is good for

Judge whether enlarging low-resolution archival footage preserves marks that matter to the edit. [Source 1](https://github.com/lalusaud/vesper/blob/main/README.md) [Source 2](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/model_catalog.py) [Source 3](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/app.py) [Source 4](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/package.json) [Source 5](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/pyproject.toml) [Source 6](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/models.css) [Source 7](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/index.html) [Source 8](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/App.tsx) [Source 9](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/backends.py) [Source 10](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/pipeline.py)

### Demo & examples

Suggested exercise, untested. Compare moving text, fabric and grain across adjacent frames. Reject settings that turn texture into flicker. [Source 1](https://github.com/lalusaud/vesper/blob/main/README.md) [Source 2](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/model_catalog.py) [Source 3](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/app.py) [Source 4](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/package.json) [Source 5](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/pyproject.toml) [Source 6](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/models.css) [Source 7](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/index.html) [Source 8](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/App.tsx) [Source 9](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/backends.py) [Source 10](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/pipeline.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/lalusaud/vesper/blob/main/README.md) [Source 2](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/model_catalog.py) [Source 3](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/app.py) [Source 4](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/package.json) [Source 5](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/pyproject.toml) [Source 6](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/models.css) [Source 7](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/index.html) [Source 8](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/App.tsx) [Source 9](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/backends.py) [Source 10](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/pipeline.py)

1. Review the Python and Electron setup in the repository. In the project environment the guide uses python -m pip install -e . followed by npm install.
2. Start the desktop development shell with npm run dev. Allow for additional dependencies and model downloads on first processing.
### First project

Use a copy of cleared material. [Source 1](https://github.com/lalusaud/vesper/blob/main/README.md) [Source 2](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/model_catalog.py) [Source 3](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/app.py) [Source 4](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/models.css) [Source 5](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/index.html) [Source 6](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/App.tsx) [Source 7](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/backends.py) [Source 8](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/pipeline.py)

1. Import a short copy and inspect frame dimensions, rate and audio presence.
2. Choose the general Real-ESRGAN option and compare the result with the input before exporting a long sequence.
### Hardware & software

Setup requirements [Source 1](https://github.com/lalusaud/vesper/blob/main/README.md) [Source 2](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/model_catalog.py) [Source 3](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/app.py) [Source 4](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/package.json) [Source 5](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/pyproject.toml) [Source 6](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/models.css) [Source 7](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/index.html) [Source 8](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/App.tsx) [Source 9](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/backends.py) [Source 10](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/pipeline.py)

- **Hardware:** Compute needs vary by engine. The project gives no single memory or GPU requirement for all routes. Plan space for the environment, weights and outputs.
- **Software:** The README describes Windows, macOS and Linux with Electron, React, a Python service and FFmpeg. Backend support varies by platform.
- **Platforms:** See the documented scope for macOS, Windows, Linux.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/lalusaud/vesper/blob/main/LICENSE) [Source 2](https://github.com/lalusaud/vesper/blob/main/README.md) [Source 3](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/model_catalog.py) [Source 4](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/app.py) [Source 5](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/package.json) [Source 6](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/pyproject.toml) [Source 7](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/models.css) [Source 8](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/index.html) [Source 9](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/App.tsx) [Source 10](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/backends.py) [Source 11](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/pipeline.py)

- **Code:** Apache-2.0
- **Weights:** The first job can fetch source, packages and model files. Check the upstream Real-ESRGAN and SeedVR2 terms separately and account for local compute.
- **Commercial:** Review notice, change and patent terms before distribution. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

The publisher explicitly describes the desktop application as an early, incomplete implementation. Check playback, audio and export stability on a short copy. [Source 1](https://github.com/lalusaud/vesper/blob/main/README.md) [Source 2](https://github.com/lalusaud/vesper/releases/tag/v0.2.0) [Source 3](https://github.com/lalusaud/vesper/commit/297e09c6915564c36bc2a8a20506542c9610cf8c)

### Limitations

The publisher explicitly describes the desktop application as an early, incomplete implementation. Check playback, audio and export stability on a short copy. [Source 1](https://github.com/lalusaud/vesper/blob/main/README.md) [Source 2](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/model_catalog.py) [Source 3](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/app.py) [Source 4](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/package.json) [Source 5](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/pyproject.toml) [Source 6](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/models.css) [Source 7](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/index.html) [Source 8](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/renderer/src/App.tsx) [Source 9](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/backends.py) [Source 10](https://github.com/lalusaud/vesper/blob/297e09c6915564c36bc2a8a20506542c9610cf8c/upscaler/core/pipeline.py)

### Get the tool

- [Repository](https://github.com/lalusaud/vesper)
- [Documentation](https://github.com/lalusaud/vesper/blob/main/README.md)

## Opsis

Video, animation & film · Storyboarding, narrative & comics · Motion capture & character animation

First detailed guide in this library.

### Quality assessment: Quality unverified

Automated checks may miss a wrong camera direction or a mismatch in character appearance between shots.

Scope: Align a short visual sequence with beats in an original audio track and keep a record of failed takes.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/BuboTheWise/Opsis/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/BuboTheWise/Opsis/blob/main/README.md)
- **Reproducible setup · documented:** The documented command-line path uses a shell, the Opsis commands, WanGP and FFmpeg. The guide also describes freeing memory used by Ollama. The current GPU setup uses Python 3.11 or 3.12. Cross-platform compatibility is unconfirmed. Reproduction unconfirmed. [Source](https://github.com/BuboTheWise/Opsis/blob/main/README.md) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/pyproject.toml) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/docs/SPEC.md)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/BuboTheWise/Opsis/commit/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Verify the particular Wan 2.2 weights and WanGP dependencies separately. Local retries add compute cost. The mock path cannot establish visual quality. [Source](https://github.com/BuboTheWise/Opsis/blob/main/README.md) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/qa.py) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/pyproject.toml) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/cli.py) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/vram.py) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/docs/SPEC.md) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/assemble.py) [Source](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/backends.py) [Source](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/cli.py) [Source](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/qa.py) [Source](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/assemble.py)

Automated checks may miss a wrong camera direction or a mismatch in character appearance between shots. Source review only. We did not install or run it.

### How it uses AI

Opsis orchestrates WanGP renders with Wan 2.2, checks individual shots and can retry a failed shot before FFmpeg assembly. [Source](https://github.com/BuboTheWise/Opsis/blob/main/README.md) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/qa.py) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/pyproject.toml) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/cli.py) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/vram.py) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/docs/SPEC.md) [Source](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/assemble.py) [Source](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/backends.py) [Source](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/cli.py) [Source](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/qa.py) [Source](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/assemble.py)

### Introduction

Opsis orchestrates WanGP renders with Wan 2.2, checks individual shots and can retry a failed shot before FFmpeg assembly. [Source 1](https://github.com/BuboTheWise/Opsis/blob/main/README.md) [Source 2](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/qa.py) [Source 3](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/pyproject.toml) [Source 4](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/cli.py) [Source 5](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/vram.py) [Source 6](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/docs/SPEC.md) [Source 7](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/assemble.py) [Source 8](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/backends.py) [Source 9](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/cli.py) [Source 10](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/qa.py) [Source 11](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/assemble.py)

### What it is good for

Align a short visual sequence with beats in an original audio track and keep a record of failed takes. [Source 1](https://github.com/BuboTheWise/Opsis/blob/main/README.md) [Source 2](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/qa.py) [Source 3](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/pyproject.toml) [Source 4](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/cli.py) [Source 5](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/vram.py) [Source 6](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/docs/SPEC.md) [Source 7](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/assemble.py) [Source 8](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/backends.py) [Source 9](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/cli.py) [Source 10](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/qa.py) [Source 11](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/assemble.py)

### Demo & examples

Suggested exercise, untested. Plan a three-shot sequence around one audible accent and compare the cut point in the final assembly against the original cue. [Source 1](https://github.com/BuboTheWise/Opsis/blob/main/README.md) [Source 2](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/qa.py) [Source 3](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/pyproject.toml) [Source 4](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/cli.py) [Source 5](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/vram.py) [Source 6](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/docs/SPEC.md) [Source 7](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/assemble.py) [Source 8](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/backends.py) [Source 9](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/cli.py) [Source 10](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/qa.py) [Source 11](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/assemble.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/BuboTheWise/Opsis/blob/main/README.md) [Source 2](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/qa.py) [Source 3](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/pyproject.toml) [Source 4](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/cli.py) [Source 5](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/vram.py) [Source 6](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/docs/SPEC.md) [Source 7](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/assemble.py) [Source 8](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/backends.py) [Source 9](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/cli.py) [Source 10](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/qa.py) [Source 11](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/assemble.py)

1. Review the bootstrap options and start with the documented dry run that skips model downloads.
2. Verify the selected hardware profile and WanGP setup with the project diagnostics before generating.
### First project

Use a copy of cleared material. [Source 1](https://github.com/BuboTheWise/Opsis/blob/main/README.md) [Source 2](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/qa.py) [Source 3](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/cli.py) [Source 4](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/vram.py) [Source 5](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/docs/SPEC.md) [Source 6](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/assemble.py) [Source 7](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/backends.py) [Source 8](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/cli.py) [Source 9](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/qa.py) [Source 10](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/assemble.py)

1. Prepare the storyboard and run the mock backend to check shot planning.
2. For real generation choose the WanGP CLI backend. Inspect the per-shot manifest and review the clips before assembly.
### Hardware & software

Setup requirements [Source 1](https://github.com/BuboTheWise/Opsis/blob/main/README.md) [Source 2](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/qa.py) [Source 3](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/pyproject.toml) [Source 4](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/cli.py) [Source 5](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/vram.py) [Source 6](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/docs/SPEC.md) [Source 7](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/assemble.py) [Source 8](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/backends.py) [Source 9](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/cli.py) [Source 10](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/qa.py) [Source 11](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/assemble.py)

- **Hardware:** The project targets a 24 GB GPU render host. It gives no universal memory minimum covering other profiles.
- **Software:** The documented command-line path uses a shell, the Opsis commands, WanGP and FFmpeg. The guide also describes freeing memory used by Ollama. The current GPU setup uses Python 3.11 or 3.12. Cross-platform compatibility is unconfirmed.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/BuboTheWise/Opsis/blob/main/LICENSE) [Source 2](https://github.com/BuboTheWise/Opsis/blob/main/README.md) [Source 3](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/qa.py) [Source 4](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/pyproject.toml) [Source 5](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/cli.py) [Source 6](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/vram.py) [Source 7](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/docs/SPEC.md) [Source 8](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/assemble.py) [Source 9](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/backends.py) [Source 10](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/cli.py) [Source 11](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/qa.py) [Source 12](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/assemble.py)

- **Code:** MIT
- **Weights:** Verify the particular Wan 2.2 weights and WanGP dependencies separately. Local retries add compute cost. The mock path cannot establish visual quality.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Total cost is unknown. Budget for hardware, hosting and rights.

### Why it merits attention

Automated checks may miss a wrong camera direction or a mismatch in character appearance between shots. [Source 1](https://github.com/BuboTheWise/Opsis/blob/main/README.md) [Source 2](https://github.com/BuboTheWise/Opsis/commit/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b)

### Limitations

Automated checks may miss a wrong camera direction or a mismatch in character appearance between shots. [Source 1](https://github.com/BuboTheWise/Opsis/blob/main/README.md) [Source 2](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/qa.py) [Source 3](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/pyproject.toml) [Source 4](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/cli.py) [Source 5](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/vram.py) [Source 6](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/docs/SPEC.md) [Source 7](https://github.com/BuboTheWise/Opsis/blob/f0322176b019f5ead6eccbb5b62ef4b092b4c944/src/opsis/assemble.py) [Source 8](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/backends.py) [Source 9](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/cli.py) [Source 10](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/qa.py) [Source 11](https://github.com/BuboTheWise/Opsis/blob/7ed6c6e3801fd709b6bce00d1ce4ef8cbd6dde3b/src/opsis/assemble.py)

### Get the tool

- [Repository](https://github.com/BuboTheWise/Opsis)
- [Documentation](https://github.com/BuboTheWise/Opsis/blob/main/README.md)

## chimeraEDIT

Video, animation & film · Editing, captions & post-production · Motion capture & character animation

First detailed guide in this library.

### Quality assessment: Quality unverified

The author describes direct file editing when the app is closed. Keep a copy and use the open-app workflow when evaluating changes.

Scope: Try a different entrance animation for a title without losing sight of the cut below it.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md)
- **Reproducible setup · documented:** The publisher specifies macOS 14 or newer and the Xcode Command Line Tools. An MCP client is needed for the agent route. Reproduction unconfirmed. [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/TOOL-CALLS.md) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/UI.md)
- **Maintenance and support · documented:** Revision dated 2026-12-25. Ongoing support is unconfirmed. [Source](https://github.com/wo1fs-1fx/chimeraEDIT/releases/tag/v0.2.0) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/commit/59682e5cfea94e93936349c9f804bea64a8c6061)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Agent access, pricing and handling of footage depend on the client. Check file permissions before connecting a workspace. [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/MCP.swift) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Resources/chimerafx/video.js) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditCore/Model.swift) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/Speech.swift) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/scripts/tool-calls/fake-model.mjs) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/TOOL-CALLS.md) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/UI.md)

The author describes direct file editing when the app is closed. Keep a copy and use the open-app workflow when evaluating changes. Source review only. We did not install or run it.

### How it uses AI

An AI agent can change a Mac video project through MCP while the editor displays the timeline and keyframes. [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/MCP.swift) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Resources/chimerafx/video.js) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditCore/Model.swift) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/Speech.swift) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/scripts/tool-calls/fake-model.mjs) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/TOOL-CALLS.md) [Source](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/UI.md)

### Introduction

An AI agent can change a Mac video project through MCP while the editor displays the timeline and keyframes. [Source 1](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md) [Source 2](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/MCP.swift) [Source 3](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Resources/chimerafx/video.js) [Source 4](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditCore/Model.swift) [Source 5](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/Speech.swift) [Source 6](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/scripts/tool-calls/fake-model.mjs) [Source 7](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/TOOL-CALLS.md) [Source 8](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/UI.md)

### What it is good for

Try a different entrance animation for a title without losing sight of the cut below it. [Source 1](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md) [Source 2](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/MCP.swift) [Source 3](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Resources/chimerafx/video.js) [Source 4](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditCore/Model.swift) [Source 5](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/Speech.swift) [Source 6](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/scripts/tool-calls/fake-model.mjs) [Source 7](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/TOOL-CALLS.md) [Source 8](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/UI.md)

### Demo & examples

Suggested exercise, untested. Shift a title by a few frames, then verify the attachment of adjacent layers and the rhythm of the underlying shot. [Source 1](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md) [Source 2](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/MCP.swift) [Source 3](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Resources/chimerafx/video.js) [Source 4](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditCore/Model.swift) [Source 5](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/Speech.swift) [Source 6](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/scripts/tool-calls/fake-model.mjs) [Source 7](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/TOOL-CALLS.md) [Source 8](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/UI.md)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md) [Source 2](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/MCP.swift) [Source 3](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Resources/chimerafx/video.js) [Source 4](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditCore/Model.swift) [Source 5](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/Speech.swift) [Source 6](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/scripts/tool-calls/fake-model.mjs) [Source 7](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/TOOL-CALLS.md) [Source 8](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/UI.md)

1. Install the Xcode Command Line Tools on the supported Mac and review the project build scripts.
2. The documented scripts/build-app.sh creates the application. Follow the installation guide and register the MCP helper in the client.
### First project

Use a copy of cleared material. [Source 1](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md) [Source 2](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/MCP.swift) [Source 3](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Resources/chimerafx/video.js) [Source 4](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditCore/Model.swift) [Source 5](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/Speech.swift) [Source 6](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/scripts/tool-calls/fake-model.mjs) [Source 7](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/TOOL-CALLS.md) [Source 8](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/UI.md)

1. Open a duplicate project in the app and ask for one keyframe edit.
2. Inspect the change in the timeline and play the transition. Use undo to compare the old and new versions.
### Hardware & software

Setup requirements [Source 1](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md) [Source 2](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/MCP.swift) [Source 3](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Resources/chimerafx/video.js) [Source 4](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditCore/Model.swift) [Source 5](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/Speech.swift) [Source 6](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/scripts/tool-calls/fake-model.mjs) [Source 7](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/TOOL-CALLS.md) [Source 8](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/UI.md)

- **Hardware:** Apple silicon is specified. A RAM or free-space minimum for this edit is unconfirmed.
- **Software:** The publisher specifies macOS 14 or newer and the Xcode Command Line Tools. An MCP client is needed for the agent route.
- **Platforms:** See the documented scope for macOS.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/LICENSE) [Source 2](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md) [Source 3](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/MCP.swift) [Source 4](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Resources/chimerafx/video.js) [Source 5](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditCore/Model.swift) [Source 6](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/Speech.swift) [Source 7](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/scripts/tool-calls/fake-model.mjs) [Source 8](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/TOOL-CALLS.md) [Source 9](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/UI.md)

- **Code:** MIT
- **Weights:** Agent access, pricing and handling of footage depend on the client. Check file permissions before connecting a workspace.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Total cost is unknown. Budget for hardware, hosting and rights.

### Why it merits attention

The author describes direct file editing when the app is closed. Keep a copy and use the open-app workflow when evaluating changes. [Source 1](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md) [Source 2](https://github.com/wo1fs-1fx/chimeraEDIT/releases/tag/v0.2.0) [Source 3](https://github.com/wo1fs-1fx/chimeraEDIT/commit/59682e5cfea94e93936349c9f804bea64a8c6061)

### Limitations

The author describes direct file editing when the app is closed. Keep a copy and use the open-app workflow when evaluating changes. [Source 1](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md) [Source 2](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/MCP.swift) [Source 3](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Resources/chimerafx/video.js) [Source 4](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditCore/Model.swift) [Source 5](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/Sources/EditAgent/Speech.swift) [Source 6](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/scripts/tool-calls/fake-model.mjs) [Source 7](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/TOOL-CALLS.md) [Source 8](https://github.com/wo1fs-1fx/chimeraEDIT/blob/59682e5cfea94e93936349c9f804bea64a8c6061/docs/UI.md)

### Get the tool

- [Repository](https://github.com/wo1fs-1fx/chimeraEDIT)
- [Documentation](https://github.com/wo1fs-1fx/chimeraEDIT/blob/main/README.md)

## ComfyUI Music2Video

Motion capture & character animation · Video, animation & film · Synchronizing song lyrics for karaoke and captions

First detailed guide in this library.

### Quality assessment: Quality unverified

Transcription errors can move the visual emphasis away from the intended phrase. Review the prompt list against the audio before enabling paid stages.

Scope: Draft a timed visual treatment for an original performance before spending money on generation.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/main/LICENSE)
- **Creative results · unknown:** The proposed exercise has no independently verified outcome. [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md)
- **Reproducible setup · documented:** The node runs in ComfyUI. The README distinguishes LM Studio 0.4 or later for model management from the separate inference interface. A complete platform list is unconfirmed. Reproduction unconfirmed. [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/pyproject.toml) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/requirements.txt)
- **Maintenance and support · documented:** Revision dated 2026-08-31. Ongoing support is unconfirmed. [Source](https://github.com/marpogiii-code/comfyui-music2video/commit/48295b03ea0af0c45508ef2cc8abd00ef3a92611)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Review Whisper and language model terms separately. A cloud writer can receive project material, and optional image and video providers may bill for rendering. [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/video.py) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/render.py) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/pyproject.toml) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/requirements.txt) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/audio_io.py) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/providers.py) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/llm_stages.py)

Transcription errors can move the visual emphasis away from the intended phrase. Review the prompt list against the audio before enabling paid stages. Source review only. We did not install or run it.

### How it uses AI

Whisper times the words of a recording and a language model turns the analysis into art direction and shot descriptions. Rendering is optional. [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/video.py) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/render.py) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/pyproject.toml) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/requirements.txt) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/audio_io.py) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/providers.py) [Source](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/llm_stages.py)

### Introduction

Whisper times the words of a recording and a language model turns the analysis into art direction and shot descriptions. Rendering is optional. [Source 1](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md) [Source 2](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/video.py) [Source 3](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/render.py) [Source 4](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/pyproject.toml) [Source 5](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/requirements.txt) [Source 6](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/audio_io.py) [Source 7](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/providers.py) [Source 8](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/llm_stages.py)

### What it is good for

Draft a timed visual treatment for an original performance before spending money on generation. [Source 1](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md) [Source 2](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/video.py) [Source 3](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/render.py) [Source 4](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/pyproject.toml) [Source 5](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/requirements.txt) [Source 6](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/audio_io.py) [Source 7](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/providers.py) [Source 8](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/llm_stages.py)

### Demo & examples

Suggested exercise, untested. Compare an instrumental pause and the next vocal entrance. Remove any invented words and retime the related shot. [Source 1](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md) [Source 2](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/video.py) [Source 3](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/render.py) [Source 4](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/pyproject.toml) [Source 5](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/requirements.txt) [Source 6](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/audio_io.py) [Source 7](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/providers.py) [Source 8](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/llm_stages.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md) [Source 2](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/video.py) [Source 3](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/render.py) [Source 4](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/pyproject.toml) [Source 5](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/requirements.txt) [Source 6](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/audio_io.py) [Source 7](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/providers.py) [Source 8](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/llm_stages.py)

1. Use ComfyUI Manager to find Music2Video, review its dependencies and restart the host after installation.
2. Configure a supported language model provider. The default local path uses LM Studio.
### First project

Use a copy of cleared material. [Source 1](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md) [Source 2](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/video.py) [Source 3](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/render.py) [Source 4](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/audio_io.py) [Source 5](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/providers.py) [Source 6](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/llm_stages.py)

1. Supply an authorized recording and inspect the word timing, beat grid and section changes.
2. Generate the shot prompts with rendering disabled and revise one section at a time.
### Hardware & software

Setup requirements [Source 1](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md) [Source 2](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/video.py) [Source 3](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/render.py) [Source 4](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/pyproject.toml) [Source 5](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/requirements.txt) [Source 6](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/audio_io.py) [Source 7](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/providers.py) [Source 8](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/llm_stages.py)

- **Hardware:** Whisper Large v3 uses the GPU by default and offers CPU selection. Memory needs vary with the language model and any renderer.
- **Software:** The node runs in ComfyUI. The README distinguishes LM Studio 0.4 or later for model management from the separate inference interface. A complete platform list is unconfirmed.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/marpogiii-code/comfyui-music2video/blob/main/LICENSE) [Source 2](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md) [Source 3](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/video.py) [Source 4](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/render.py) [Source 5](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/pyproject.toml) [Source 6](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/requirements.txt) [Source 7](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/audio_io.py) [Source 8](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/providers.py) [Source 9](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/llm_stages.py)

- **Code:** MIT
- **Weights:** Review Whisper and language model terms separately. A cloud writer can receive project material, and optional image and video providers may bill for rendering.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Confirm any service and hosting charges before use. The total depends on the chosen setup.

### Why it merits attention

Transcription errors can move the visual emphasis away from the intended phrase. Review the prompt list against the audio before enabling paid stages. [Source 1](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md) [Source 2](https://github.com/marpogiii-code/comfyui-music2video/commit/48295b03ea0af0c45508ef2cc8abd00ef3a92611)

### Limitations

Transcription errors can move the visual emphasis away from the intended phrase. Review the prompt list against the audio before enabling paid stages. [Source 1](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md) [Source 2](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/video.py) [Source 3](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/render.py) [Source 4](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/pyproject.toml) [Source 5](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/requirements.txt) [Source 6](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/audio_io.py) [Source 7](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/providers.py) [Source 8](https://github.com/marpogiii-code/comfyui-music2video/blob/48295b03ea0af0c45508ef2cc8abd00ef3a92611/music2prompts/llm_stages.py)

### Get the tool

- [Repository](https://github.com/marpogiii-code/comfyui-music2video)
- [Documentation](https://github.com/marpogiii-code/comfyui-music2video/blob/main/README.md)

## GRAIL-V image and text analysis

Video, animation & film · Computational art & creative coding

First detailed guide in this library.

### Quality assessment: Quality unverified

The metric covers one frame. Its score cannot establish motion continuity or whether viewers prefer the clip.

Scope: Compare prompt variants without confusing first-frame similarity with the quality of a whole animation.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/LICENSE)
- **Creative results · documented:** The paper repository reports different CLIP score directions for solo and complex scenes. These publisher comparisons concern opening frames. [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_image_text.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/neuromorphic_prompt_translator.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/run_lpips_fvd.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_scores.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/steps_vs_lpips_sweep.py)
- **Reproducible setup · documented:** The scoring scripts use Python and model libraries. The separate generation sweep calls for ComfyUI and LTX-2. No operating system minimum is stated. Reproduction unconfirmed. [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_image_text.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/neuromorphic_prompt_translator.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/run_lpips_fvd.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_scores.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/steps_vs_lpips_sweep.py)
- **Maintenance and support · documented:** Revision dated 2026-06-10. Ongoing support is unconfirmed. [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/commit/d0e1a59bab7c969c3c74aa7ca16efca550bb1176)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · documented:** Check CLIP model permissions and the rights to each test image. A generation rerun adds separate model dependencies and compute. [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_image_text.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/neuromorphic_prompt_translator.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/run_lpips_fvd.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_scores.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/steps_vs_lpips_sweep.py)

The metric covers one frame. Its score cannot establish motion continuity or whether viewers prefer the clip. Source review only. We did not install or run it.

### How it uses AI

A CLIP analysis script compares an animated WebP's opening frame with its prompt to study how literal and emotional descriptions affect alignment. [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_image_text.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/neuromorphic_prompt_translator.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/run_lpips_fvd.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_scores.py) [Source](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/steps_vs_lpips_sweep.py)

### Introduction

A CLIP analysis script compares an animated WebP's opening frame with its prompt to study how literal and emotional descriptions affect alignment. [Source 1](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source 2](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_image_text.py) [Source 3](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/neuromorphic_prompt_translator.py) [Source 4](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/run_lpips_fvd.py) [Source 5](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_scores.py) [Source 6](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/steps_vs_lpips_sweep.py)

### What it is good for

Compare prompt variants without confusing first-frame similarity with the quality of a whole animation. [Source 1](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source 2](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_image_text.py) [Source 3](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/neuromorphic_prompt_translator.py) [Source 4](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/run_lpips_fvd.py) [Source 5](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_scores.py) [Source 6](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/steps_vs_lpips_sweep.py)

### Demo & examples

Suggested exercise, untested. Compare one simple scene with a crowded one, then note where the score disagrees with your judgment of the movement. [Source 1](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source 2](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_image_text.py) [Source 3](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/neuromorphic_prompt_translator.py) [Source 4](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/run_lpips_fvd.py) [Source 5](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_scores.py) [Source 6](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/steps_vs_lpips_sweep.py)

### Install

Use an isolated environment and review the listed dependencies. [Source 1](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source 2](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_image_text.py) [Source 3](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/neuromorphic_prompt_translator.py) [Source 4](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/run_lpips_fvd.py) [Source 5](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_scores.py) [Source 6](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/steps_vs_lpips_sweep.py)

1. Create a Python environment and install the research dependencies listed in the README, including PyTorch, Transformers, Pillow and WebP support.
2. Check the supplied example layout for generated assets and their matching prompts.
### First project

Use a copy of cleared material. [Source 1](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source 2](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_image_text.py) [Source 3](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/neuromorphic_prompt_translator.py) [Source 4](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/run_lpips_fvd.py) [Source 5](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_scores.py) [Source 6](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/steps_vs_lpips_sweep.py)

1. Use code/compute_clip_image_text.py on the documented comparison inputs and inspect the two groups of scores.
2. Play each clip and compare motion by eye before drawing conclusions.
### Hardware & software

Setup requirements [Source 1](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source 2](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_image_text.py) [Source 3](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/neuromorphic_prompt_translator.py) [Source 4](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/run_lpips_fvd.py) [Source 5](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_scores.py) [Source 6](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/steps_vs_lpips_sweep.py)

- **Hardware:** RAM and accelerator minima for the scoring pass are not specified. Budget separately for any generation sweep.
- **Software:** The scoring scripts use Python and model libraries. The separate generation sweep calls for ComfyUI and LTX-2. No operating system minimum is stated.
- **Platforms:** Operating system support is unspecified in the reviewed material.

### License, model weights & costs

We reviewed the full software license. [Source 1](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/LICENSE) [Source 2](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source 3](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_image_text.py) [Source 4](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/neuromorphic_prompt_translator.py) [Source 5](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/run_lpips_fvd.py) [Source 6](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_scores.py) [Source 7](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/steps_vs_lpips_sweep.py)

- **Code:** MIT
- **Weights:** Check CLIP model permissions and the rights to each test image. A generation rerun adds separate model dependencies and compute.
- **Commercial:** Keep copyright and permission notices in copies and substantial portions. Check model, service and media rights separately.
- **Cost:** Total cost is unknown. Budget for hardware, hosting and rights.

### Why it merits attention

The metric covers one frame. Its score cannot establish motion continuity or whether viewers prefer the clip. [Source 1](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source 2](https://github.com/Scottcjn/grail-v-emotional-grounding/commit/d0e1a59bab7c969c3c74aa7ca16efca550bb1176)

### Limitations

The metric covers one frame. Its score cannot establish motion continuity or whether viewers prefer the clip. [Source 1](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md) [Source 2](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_image_text.py) [Source 3](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/neuromorphic_prompt_translator.py) [Source 4](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/run_lpips_fvd.py) [Source 5](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/compute_clip_scores.py) [Source 6](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/d0e1a59bab7c969c3c74aa7ca16efca550bb1176/code/steps_vs_lpips_sweep.py)

### Get the tool

- [Repository](https://github.com/Scottcjn/grail-v-emotional-grounding)
- [Documentation](https://github.com/Scottcjn/grail-v-emotional-grounding/blob/main/README.md)

## Additional open-source AI discoveries

Creative AI relevance and software license screened. Full installation, requirements and quality profiles are pending.

### MiniMax H3 ComfyUI workflows · MIT

Check fine lines and color casts in a widescreen illustration.
The wallpaper branch generates imagery with Qwen Image and applies Real-ESRGAN upscaling before resampling for a 4K layout.
Check Qwen and upscaler terms, custom nodes and the memory required by each graph.

### Quality assessment: Quality unverified

Check Qwen and upscaler terms, custom nodes and the memory required by each graph.

Scope: Check fine lines and color casts in a widescreen illustration.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Check Qwen and upscaler terms, custom nodes and the memory required by each graph. [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/main/README.md) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/custom_nodes/ComfyUI-PhotoEnhancePost/nodes.py) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/custom_nodes/ComfyUI-PhotoEnhancePost/__init__.py) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/pyproject.toml) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/__init__.py) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/nodes/utils.py) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/nodes/director.py)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/releases/tag/wallpaper-v1.3) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/commit/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Check Qwen and upscaler terms, custom nodes and the memory required by each graph. [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/main/README.md) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/custom_nodes/ComfyUI-PhotoEnhancePost/nodes.py) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/custom_nodes/ComfyUI-PhotoEnhancePost/__init__.py) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/pyproject.toml) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/__init__.py) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/nodes/utils.py) [Source](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/nodes/director.py)

Check Qwen and upscaler terms, custom nodes and the memory required by each graph. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/main/README.md)
- [Complete software license](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/commit/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4)
- [Source review of custom_nodes/ComfyUI-PhotoEnhancePost/nodes.py](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/custom_nodes/ComfyUI-PhotoEnhancePost/nodes.py)
- [Source review of custom_nodes/ComfyUI-PhotoEnhancePost/__init__.py](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/custom_nodes/ComfyUI-PhotoEnhancePost/__init__.py)
- [Source review of pyproject.toml](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/pyproject.toml)
- [Source review of __init__.py](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/__init__.py)
- [Source review of nodes/utils.py](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/nodes/utils.py)
- [Source review of nodes/director.py](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/blob/ac7bd0934d04ac3ca9e6db84f9478080d1f6fcf4/nodes/director.py)
- [Release notes for wallpaper-v1.3](https://github.com/IronManVincent/comfyui-minimax-h3-r2v-longvideo/releases/tag/wallpaper-v1.3)
### VideoForge · MIT

Turn an article you own into a narrated vertical storyboard.
A language model condenses article text into three scenes with visual descriptions. Edge TTS supplies the voice and caption timing.
Confirm service access, text handling and rights to any illustrations. Fact-check condensed narration.

### Quality assessment: Quality unverified

Confirm service access, text handling and rights to any illustrations. Fact-check condensed narration.

Scope: Turn an article you own into a narrated vertical storyboard.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Suraj-1526/VideoForge/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/Suraj-1526/VideoForge/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Confirm service access, text handling and rights to any illustrations. Fact-check condensed narration. [Source](https://github.com/Suraj-1526/VideoForge/blob/main/README.md) [Source](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/lib/video.js) [Source](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/lib/voice.js) [Source](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/lib/images.js) [Source](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/index.js) [Source](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/lib/jobs.js)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/Suraj-1526/VideoForge/commit/dbfa4636a0357001fc721dc5df8c1f06c7518624)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Confirm service access, text handling and rights to any illustrations. Fact-check condensed narration. [Source](https://github.com/Suraj-1526/VideoForge/blob/main/README.md) [Source](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/lib/video.js) [Source](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/lib/voice.js) [Source](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/lib/images.js) [Source](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/index.js) [Source](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/lib/jobs.js)

Confirm service access, text handling and rights to any illustrations. Fact-check condensed narration. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/Suraj-1526/VideoForge/blob/main/README.md)
- [Complete software license](https://github.com/Suraj-1526/VideoForge/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/Suraj-1526/VideoForge/commit/dbfa4636a0357001fc721dc5df8c1f06c7518624)
- [Source review of backend/lib/video.js](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/lib/video.js)
- [Source review of backend/lib/voice.js](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/lib/voice.js)
- [Source review of backend/lib/images.js](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/lib/images.js)
- [Source review of backend/index.js](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/index.js)
- [Source review of backend/lib/jobs.js](https://github.com/Suraj-1526/VideoForge/blob/dbfa4636a0357001fc721dc5df8c1f06c7518624/backend/lib/jobs.js)
### Motion Explainer Factory · MIT

Proof spoken explanations before timing the visual highlights.
Whisper checks generated narration against the intended script in a workflow that uses programmatic motion graphics.
Check the recognition language, voice service costs and permission to reproduce each captured source.

### Quality assessment: Quality unverified

Check the recognition language, voice service costs and permission to reproduce each captured source.

Scope: Proof spoken explanations before timing the visual highlights.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/a7662888/motion-explainer-factory/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/a7662888/motion-explainer-factory/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Check the recognition language, voice service costs and permission to reproduce each captured source. [Source](https://github.com/a7662888/motion-explainer-factory/blob/main/README.md) [Source](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/scripts/caption_burner.py) [Source](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/scripts/audit_voiceover.py) [Source](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/requirements.txt) [Source](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/engine/motion_explainer/src/components/SingleLineCaption.tsx) [Source](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/engine/motion_explainer/src/compositions/MotionExplainerVideo.tsx) [Source](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/scripts/bootstrap.py) [Source](https://github.com/a7662888/motion-explainer-factory/blob/0a7115de08cfe7423fabf5965d358e4d251b6434/scripts/audit_voiceover.py)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/a7662888/motion-explainer-factory/commit/0a7115de08cfe7423fabf5965d358e4d251b6434)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Check the recognition language, voice service costs and permission to reproduce each captured source. [Source](https://github.com/a7662888/motion-explainer-factory/blob/main/README.md) [Source](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/scripts/caption_burner.py) [Source](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/scripts/audit_voiceover.py) [Source](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/requirements.txt) [Source](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/engine/motion_explainer/src/components/SingleLineCaption.tsx) [Source](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/engine/motion_explainer/src/compositions/MotionExplainerVideo.tsx) [Source](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/scripts/bootstrap.py) [Source](https://github.com/a7662888/motion-explainer-factory/blob/0a7115de08cfe7423fabf5965d358e4d251b6434/scripts/audit_voiceover.py)

Check the recognition language, voice service costs and permission to reproduce each captured source. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/a7662888/motion-explainer-factory/blob/main/README.md)
- [Complete software license](https://github.com/a7662888/motion-explainer-factory/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/a7662888/motion-explainer-factory/commit/0a7115de08cfe7423fabf5965d358e4d251b6434)
- [Source review of scripts/caption_burner.py](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/scripts/caption_burner.py)
- [Source review of scripts/audit_voiceover.py](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/scripts/audit_voiceover.py)
- [Source review of requirements.txt](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/requirements.txt)
- [Source review of engine/motion_explainer/src/components/SingleLineCaption.tsx](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/engine/motion_explainer/src/components/SingleLineCaption.tsx)
- [Source review of engine/motion_explainer/src/compositions/MotionExplainerVideo.tsx](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/engine/motion_explainer/src/compositions/MotionExplainerVideo.tsx)
- [Source review of scripts/bootstrap.py](https://github.com/a7662888/motion-explainer-factory/blob/e7d4d5ac530248bb4498fe46cbfe1b88525433ec/scripts/bootstrap.py)
- [Source review of scripts/audit_voiceover.py](https://github.com/a7662888/motion-explainer-factory/blob/0a7115de08cfe7423fabf5965d358e4d251b6434/scripts/audit_voiceover.py)
### Shorts Forge · MIT

Test bilingual spoken timing for an original short explainer.
Edge TTS voices a structured scene script with support for Hindi and English narration. FFmpeg is used in the video workflow.
Verify Devanagari number pronunciation and terms for the selected online voice before rendering.

### Quality assessment: Quality unverified

Verify Devanagari number pronunciation and terms for the selected online voice before rendering.

Scope: Test bilingual spoken timing for an original short explainer.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Verify Devanagari number pronunciation and terms for the selected online voice before rendering. [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/main/README.md) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/audio.py) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/render.py) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/pyproject.toml) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/requirements.txt) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/cli.py) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/config.py) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/timing.py)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/antrikshsharma093-hub/shorts-forge/commit/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Verify Devanagari number pronunciation and terms for the selected online voice before rendering. [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/main/README.md) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/audio.py) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/render.py) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/pyproject.toml) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/requirements.txt) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/cli.py) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/config.py) [Source](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/timing.py)

Verify Devanagari number pronunciation and terms for the selected online voice before rendering. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/antrikshsharma093-hub/shorts-forge/blob/main/README.md)
- [Complete software license](https://github.com/antrikshsharma093-hub/shorts-forge/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/antrikshsharma093-hub/shorts-forge/commit/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8)
- [Source review of src/shorts_forge/audio.py](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/audio.py)
- [Source review of src/shorts_forge/render.py](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/render.py)
- [Source review of pyproject.toml](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/pyproject.toml)
- [Source review of requirements.txt](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/requirements.txt)
- [Source review of src/shorts_forge/cli.py](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/cli.py)
- [Source review of src/shorts_forge/config.py](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/config.py)
- [Source review of src/shorts_forge/timing.py](https://github.com/antrikshsharma093-hub/shorts-forge/blob/0808ccf3e0dd525f9e8e2073aad3ba29197d8eb8/src/shorts_forge/timing.py)
### Book to Audiobook · MIT

Make an accessible listening proof of your own manuscript.
Edge TTS converts authorized EPUB or PDF content to spoken chapters with separate MP3 metadata.
An internet connection is needed. Confirm provider terms, chapter ordering and treatment of private text.

### Quality assessment: Quality unverified

An internet connection is needed. Confirm provider terms, chapter ordering and treatment of private text.

Scope: Make an accessible listening proof of your own manuscript.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/dsribalaji/audiobook/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/dsribalaji/audiobook/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. An internet connection is needed. Confirm provider terms, chapter ordering and treatment of private text. [Source](https://github.com/dsribalaji/audiobook/blob/main/README.md) [Source](https://github.com/dsribalaji/audiobook/blob/2065283747e6e4fd6c17b6672010b39dd9bb2ab9/scripts/tts_convert.py) [Source](https://github.com/dsribalaji/audiobook/blob/2065283747e6e4fd6c17b6672010b39dd9bb2ab9/install.sh) [Source](https://github.com/dsribalaji/audiobook/blob/2065283747e6e4fd6c17b6672010b39dd9bb2ab9/requirements.txt) [Source](https://github.com/dsribalaji/audiobook/blob/2065283747e6e4fd6c17b6672010b39dd9bb2ab9/scripts/extract.py)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/dsribalaji/audiobook/commit/2065283747e6e4fd6c17b6672010b39dd9bb2ab9)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** An internet connection is needed. Confirm provider terms, chapter ordering and treatment of private text. [Source](https://github.com/dsribalaji/audiobook/blob/main/README.md) [Source](https://github.com/dsribalaji/audiobook/blob/2065283747e6e4fd6c17b6672010b39dd9bb2ab9/scripts/tts_convert.py) [Source](https://github.com/dsribalaji/audiobook/blob/2065283747e6e4fd6c17b6672010b39dd9bb2ab9/install.sh) [Source](https://github.com/dsribalaji/audiobook/blob/2065283747e6e4fd6c17b6672010b39dd9bb2ab9/requirements.txt) [Source](https://github.com/dsribalaji/audiobook/blob/2065283747e6e4fd6c17b6672010b39dd9bb2ab9/scripts/extract.py)

An internet connection is needed. Confirm provider terms, chapter ordering and treatment of private text. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/dsribalaji/audiobook/blob/main/README.md)
- [Complete software license](https://github.com/dsribalaji/audiobook/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/dsribalaji/audiobook/commit/2065283747e6e4fd6c17b6672010b39dd9bb2ab9)
- [Source review of scripts/tts_convert.py](https://github.com/dsribalaji/audiobook/blob/2065283747e6e4fd6c17b6672010b39dd9bb2ab9/scripts/tts_convert.py)
- [Source review of install.sh](https://github.com/dsribalaji/audiobook/blob/2065283747e6e4fd6c17b6672010b39dd9bb2ab9/install.sh)
- [Source review of requirements.txt](https://github.com/dsribalaji/audiobook/blob/2065283747e6e4fd6c17b6672010b39dd9bb2ab9/requirements.txt)
- [Source review of scripts/extract.py](https://github.com/dsribalaji/audiobook/blob/2065283747e6e4fd6c17b6672010b39dd9bb2ab9/scripts/extract.py)
### LMFlow Studio · Apache-2.0

Compare an enlarged raster asset at tile boundaries before export.
The browser workbench offers tiled Real-ESRGAN upscaling with Rust WebAssembly detail processing and ONNX inference.
Check model distribution terms, device memory and WebGPU support on the exhibition machine.

### Quality assessment: Quality unverified

Check model distribution terms, device memory and WebGPU support on the exhibition machine.

Scope: Compare an enlarged raster asset at tile boundaries before export.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared all Apache License 2.0 clauses, including copyright and patent grants, redistribution and NOTICE, trademark boundaries, warranty and liability. Other components have separate terms. [Source](https://github.com/lmflow-ai/studio/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/lmflow-ai/studio/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Check model distribution terms, device memory and WebGPU support on the exhibition machine. [Source](https://github.com/lmflow-ai/studio/blob/main/README.md) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/web/src/models.js) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/vite.config.js) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/Cargo.toml) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/package.json) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/web/index.html) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/web/src/app.js) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/web/src/i18n.js)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/lmflow-ai/studio/commit/04d19aac59ded36a5cc24307b0b133c4e4c2f680)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Check model distribution terms, device memory and WebGPU support on the exhibition machine. [Source](https://github.com/lmflow-ai/studio/blob/main/README.md) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/web/src/models.js) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/vite.config.js) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/Cargo.toml) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/package.json) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/web/index.html) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/web/src/app.js) [Source](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/web/src/i18n.js)

Check model distribution terms, device memory and WebGPU support on the exhibition machine. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/lmflow-ai/studio/blob/main/README.md)
- [Complete software license](https://github.com/lmflow-ai/studio/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/lmflow-ai/studio/commit/04d19aac59ded36a5cc24307b0b133c4e4c2f680)
- [Source review of web/src/models.js](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/web/src/models.js)
- [Source review of vite.config.js](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/vite.config.js)
- [Source review of Cargo.toml](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/Cargo.toml)
- [Source review of package.json](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/package.json)
- [Source review of web/index.html](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/web/index.html)
- [Source review of web/src/app.js](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/web/src/app.js)
- [Source review of web/src/i18n.js](https://github.com/lmflow-ai/studio/blob/04d19aac59ded36a5cc24307b0b133c4e4c2f680/web/src/i18n.js)
### Rehearsal Studio · MIT

Compare silhouettes and occlusion before committing to a render.
An AI agent can use the MCP server to block figures, make camera takes and inspect contact sheets for the director.
Check Blender, Node and FFmpeg versions and the agent's access to local files. The publisher reports a Linux test of stock Blender.

### Quality assessment: Quality unverified

Check Blender, Node and FFmpeg versions and the agent's access to local files. The publisher reports a Linux test of stock Blender.

Scope: Compare silhouettes and occlusion before committing to a render.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/aptsalt/rehearsal-studio/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/aptsalt/rehearsal-studio/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Check Blender, Node and FFmpeg versions and the agent's access to local files. The publisher reports a Linux test of stock Blender. [Source](https://github.com/aptsalt/rehearsal-studio/blob/main/README.md) [Source](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/src/app/render.js) [Source](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/blender/rehearsal_takes/render.py) [Source](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/package.json) [Source](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/mcp/store.js) [Source](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/mcp/server.js) [Source](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/index.html)
- **Maintenance and support · documented:** Revision dated 2026-12-25. Ongoing support is unconfirmed. [Source](https://github.com/aptsalt/rehearsal-studio/commit/db87c9bc549802d4c1229f108ad77257d827447f)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Check Blender, Node and FFmpeg versions and the agent's access to local files. The publisher reports a Linux test of stock Blender. [Source](https://github.com/aptsalt/rehearsal-studio/blob/main/README.md) [Source](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/src/app/render.js) [Source](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/blender/rehearsal_takes/render.py) [Source](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/package.json) [Source](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/mcp/store.js) [Source](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/mcp/server.js) [Source](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/index.html)

Check Blender, Node and FFmpeg versions and the agent's access to local files. The publisher reports a Linux test of stock Blender. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/aptsalt/rehearsal-studio/blob/main/README.md)
- [Complete software license](https://github.com/aptsalt/rehearsal-studio/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/aptsalt/rehearsal-studio/commit/db87c9bc549802d4c1229f108ad77257d827447f)
- [Source review of src/app/render.js](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/src/app/render.js)
- [Source review of blender/rehearsal_takes/render.py](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/blender/rehearsal_takes/render.py)
- [Source review of package.json](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/package.json)
- [Source review of mcp/store.js](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/mcp/store.js)
- [Source review of mcp/server.js](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/mcp/server.js)
- [Source review of index.html](https://github.com/aptsalt/rehearsal-studio/blob/db87c9bc549802d4c1229f108ad77257d827447f/index.html)
### Chitrasaar · MIT

Locate a gesture that coincides with a line of dialogue in your footage.
Claude Code or another MCP agent uses a timed transcript to choose frames to inspect before extracting a video passage.
Verify access rights, media handling and the accuracy of transcript times against the original frames.

### Quality assessment: Quality unverified

Verify access rights, media handling and the accuracy of transcript times against the original frames.

Scope: Locate a gesture that coincides with a line of dialogue in your footage.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Verify access rights, media handling and the accuracy of transcript times against the original frames. [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/main/README.md) [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/mcp.mjs) [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/transcript.mjs) [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/package.json) [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/job.mjs) [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/lib.mjs) [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/run.mjs)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/Nandivex-Technologies/chitrasaar/releases/tag/v1.0.0) [Source](https://github.com/Nandivex-Technologies/chitrasaar/commit/6181853c7e335b2c8aff31e6c26e5f624ac28932)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Verify access rights, media handling and the accuracy of transcript times against the original frames. [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/main/README.md) [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/mcp.mjs) [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/transcript.mjs) [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/package.json) [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/job.mjs) [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/lib.mjs) [Source](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/run.mjs)

Verify access rights, media handling and the accuracy of transcript times against the original frames. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/Nandivex-Technologies/chitrasaar/blob/main/README.md)
- [Complete software license](https://github.com/Nandivex-Technologies/chitrasaar/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/Nandivex-Technologies/chitrasaar/commit/6181853c7e335b2c8aff31e6c26e5f624ac28932)
- [Source review of server/mcp.mjs](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/mcp.mjs)
- [Source review of server/transcript.mjs](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/transcript.mjs)
- [Source review of package.json](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/package.json)
- [Source review of server/job.mjs](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/job.mjs)
- [Source review of server/lib.mjs](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/lib.mjs)
- [Source review of server/run.mjs](https://github.com/Nandivex-Technologies/chitrasaar/blob/6181853c7e335b2c8aff31e6c26e5f624ac28932/server/run.mjs)
- [Release notes for v1.0.0](https://github.com/Nandivex-Technologies/chitrasaar/releases/tag/v1.0.0)
### Montart · MIT

Build an alternate dialogue cut while preserving the source take.
Montazhier or an external MCP agent reads dialogue and edits a timeline on a Mac.
Review which transcript and image data reach the chosen agent and what its provider charges.

### Quality assessment: Quality unverified

Review which transcript and image data reach the chosen agent and what its provider charges.

Scope: Build an alternate dialogue cut while preserving the source take.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/kevingabeci/montart/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/kevingabeci/montart/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Review which transcript and image data reach the chosen agent and what its provider charges. [Source](https://github.com/kevingabeci/montart/blob/main/README.md) [Source](https://github.com/kevingabeci/montart/blob/9a842315992a86723f478b754f741b3eef649232/Sources/MontartUI/ChatGPT.swift) [Source](https://github.com/kevingabeci/montart/blob/9a842315992a86723f478b754f741b3eef649232/Sources/MontartUI/StoryRender.swift) [Source](https://github.com/kevingabeci/montart/blob/19b0c045c4bf58be1ec3767aee7f0ee314cb9906/Sources/MontartUI/Agent.swift) [Source](https://github.com/kevingabeci/montart/blob/19b0c045c4bf58be1ec3767aee7f0ee314cb9906/Sources/MontartUI/AgentTools.swift)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/kevingabeci/montart/commit/19b0c045c4bf58be1ec3767aee7f0ee314cb9906)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Review which transcript and image data reach the chosen agent and what its provider charges. [Source](https://github.com/kevingabeci/montart/blob/main/README.md) [Source](https://github.com/kevingabeci/montart/blob/9a842315992a86723f478b754f741b3eef649232/Sources/MontartUI/ChatGPT.swift) [Source](https://github.com/kevingabeci/montart/blob/9a842315992a86723f478b754f741b3eef649232/Sources/MontartUI/StoryRender.swift) [Source](https://github.com/kevingabeci/montart/blob/19b0c045c4bf58be1ec3767aee7f0ee314cb9906/Sources/MontartUI/Agent.swift) [Source](https://github.com/kevingabeci/montart/blob/19b0c045c4bf58be1ec3767aee7f0ee314cb9906/Sources/MontartUI/AgentTools.swift)

Review which transcript and image data reach the chosen agent and what its provider charges. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/kevingabeci/montart/blob/main/README.md)
- [Complete software license](https://github.com/kevingabeci/montart/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/kevingabeci/montart/commit/19b0c045c4bf58be1ec3767aee7f0ee314cb9906)
- [Source review of Sources/MontartUI/ChatGPT.swift](https://github.com/kevingabeci/montart/blob/9a842315992a86723f478b754f741b3eef649232/Sources/MontartUI/ChatGPT.swift)
- [Source review of Sources/MontartUI/StoryRender.swift](https://github.com/kevingabeci/montart/blob/9a842315992a86723f478b754f741b3eef649232/Sources/MontartUI/StoryRender.swift)
- [Source review of Sources/MontartUI/Agent.swift](https://github.com/kevingabeci/montart/blob/19b0c045c4bf58be1ec3767aee7f0ee314cb9906/Sources/MontartUI/Agent.swift)
- [Source review of Sources/MontartUI/AgentTools.swift](https://github.com/kevingabeci/montart/blob/19b0c045c4bf58be1ec3767aee7f0ee314cb9906/Sources/MontartUI/AgentTools.swift)
### OwnClip MCP · MIT

Record a walkthrough and turn a rough spoken explanation into captions.
The MCP adapter lets an AI assistant control screen recording, transcription, reframing and export in OwnClip.
The adapter license is separate from OwnClip plans, limits and watermarks. Review screen access and service costs.

### Quality assessment: Quality unverified

The adapter license is separate from OwnClip plans, limits and watermarks. Review screen access and service costs.

Scope: Record a walkthrough and turn a rough spoken explanation into captions.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/thealanby/ownclip-mcp/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/thealanby/ownclip-mcp/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. The adapter license is separate from OwnClip plans, limits and watermarks. Review screen access and service costs. [Source](https://github.com/thealanby/ownclip-mcp/blob/main/README.md) [Source](https://github.com/thealanby/ownclip-mcp/blob/614f5c0f61fddf206c73348fc1b2831f163857e1/src/app.ts) [Source](https://github.com/thealanby/ownclip-mcp/blob/614f5c0f61fddf206c73348fc1b2831f163857e1/src/index.ts) [Source](https://github.com/thealanby/ownclip-mcp/blob/614f5c0f61fddf206c73348fc1b2831f163857e1/package.json)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/thealanby/ownclip-mcp/commit/614f5c0f61fddf206c73348fc1b2831f163857e1)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** The adapter license is separate from OwnClip plans, limits and watermarks. Review screen access and service costs. [Source](https://github.com/thealanby/ownclip-mcp/blob/main/README.md) [Source](https://github.com/thealanby/ownclip-mcp/blob/614f5c0f61fddf206c73348fc1b2831f163857e1/src/app.ts) [Source](https://github.com/thealanby/ownclip-mcp/blob/614f5c0f61fddf206c73348fc1b2831f163857e1/src/index.ts) [Source](https://github.com/thealanby/ownclip-mcp/blob/614f5c0f61fddf206c73348fc1b2831f163857e1/package.json)

The adapter license is separate from OwnClip plans, limits and watermarks. Review screen access and service costs. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/thealanby/ownclip-mcp/blob/main/README.md)
- [Complete software license](https://github.com/thealanby/ownclip-mcp/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/thealanby/ownclip-mcp/commit/614f5c0f61fddf206c73348fc1b2831f163857e1)
- [Source review of src/app.ts](https://github.com/thealanby/ownclip-mcp/blob/614f5c0f61fddf206c73348fc1b2831f163857e1/src/app.ts)
- [Source review of src/index.ts](https://github.com/thealanby/ownclip-mcp/blob/614f5c0f61fddf206c73348fc1b2831f163857e1/src/index.ts)
- [Source review of package.json](https://github.com/thealanby/ownclip-mcp/blob/614f5c0f61fddf206c73348fc1b2831f163857e1/package.json)
### paper-video · MIT

Explain one step of a proof with a voice track paced to the symbols.
Kokoro can speak a mathematical explanation over typeset equations. Optional language model assistance can draft the narration.
Check voice files and weight rights, pronunciation, and any fee for optional narration drafting.

### Quality assessment: Quality unverified

Check voice files and weight rights, pronunciation, and any fee for optional narration drafting.

Scope: Explain one step of a proof with a voice track paced to the symbols.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Check voice files and weight rights, pronunciation, and any fee for optional narration drafting. [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/main/README.md) [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/eval/models.py) [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/papervideo/ai.py) [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/pyproject.toml) [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/paperchain/model.py) [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/papervideo/voice.py) [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/papervideo/job.py)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/thomasqin2020-cpu/paper-video/commit/b329e3dc983615ba3de7dd1c7ad18ddf8f553135)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Check voice files and weight rights, pronunciation, and any fee for optional narration drafting. [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/main/README.md) [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/eval/models.py) [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/papervideo/ai.py) [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/pyproject.toml) [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/paperchain/model.py) [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/papervideo/voice.py) [Source](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/papervideo/job.py)

Check voice files and weight rights, pronunciation, and any fee for optional narration drafting. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/thomasqin2020-cpu/paper-video/blob/main/README.md)
- [Complete software license](https://github.com/thomasqin2020-cpu/paper-video/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/thomasqin2020-cpu/paper-video/commit/b329e3dc983615ba3de7dd1c7ad18ddf8f553135)
- [Source review of eval/models.py](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/eval/models.py)
- [Source review of papervideo/ai.py](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/papervideo/ai.py)
- [Source review of pyproject.toml](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/pyproject.toml)
- [Source review of paperchain/model.py](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/paperchain/model.py)
- [Source review of papervideo/voice.py](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/papervideo/voice.py)
- [Source review of papervideo/job.py](https://github.com/thomasqin2020-cpu/paper-video/blob/b329e3dc983615ba3de7dd1c7ad18ddf8f553135/papervideo/job.py)
### Story2Anim · MIT

Lock a character description before comparing two versions of a scene.
Claude plans a story, characters, locations and shots with approval steps before scripted media production.
Verify Claude and generation service fees, continuity and rights to the resulting media.

### Quality assessment: Quality unverified

Verify Claude and generation service fees, continuity and rights to the resulting media.

Scope: Lock a character description before comparing two versions of a scene.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ttncode/story2anim/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/ttncode/story2anim/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Verify Claude and generation service fees, continuity and rights to the resulting media. [Source](https://github.com/ttncode/story2anim/blob/main/README.md) [Source](https://github.com/ttncode/story2anim/blob/101cdf3f6b968a2b08d49ebb820d596373787dc9/requirements.txt) [Source](https://github.com/ttncode/story2anim/blob/101cdf3f6b968a2b08d49ebb820d596373787dc9/.claude/skills/05-generating-composite-and-video/scripts/merge_clips.py)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/ttncode/story2anim/commit/101cdf3f6b968a2b08d49ebb820d596373787dc9)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Verify Claude and generation service fees, continuity and rights to the resulting media. [Source](https://github.com/ttncode/story2anim/blob/main/README.md) [Source](https://github.com/ttncode/story2anim/blob/101cdf3f6b968a2b08d49ebb820d596373787dc9/requirements.txt) [Source](https://github.com/ttncode/story2anim/blob/101cdf3f6b968a2b08d49ebb820d596373787dc9/.claude/skills/05-generating-composite-and-video/scripts/merge_clips.py)

Verify Claude and generation service fees, continuity and rights to the resulting media. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/ttncode/story2anim/blob/main/README.md)
- [Complete software license](https://github.com/ttncode/story2anim/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/ttncode/story2anim/commit/101cdf3f6b968a2b08d49ebb820d596373787dc9)
- [Source review of requirements.txt](https://github.com/ttncode/story2anim/blob/101cdf3f6b968a2b08d49ebb820d596373787dc9/requirements.txt)
- [Source review of .claude/skills/05-generating-composite-and-video/scripts/merge_clips.py](https://github.com/ttncode/story2anim/blob/101cdf3f6b968a2b08d49ebb820d596373787dc9/.claude/skills/05-generating-composite-and-video/scripts/merge_clips.py)
### Claude 2D Animation · MIT

Make a short speaking pose from original character art.
Claude writes animation code for supplied drawings, coordinating movement with dialogue and sound.
Check image and voice rights, Claude access and mouth timing on the final render.

### Quality assessment: Quality unverified

Check image and voice rights, Claude access and mouth timing on the final render.

Scope: Make a short speaking pose from original character art.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Check image and voice rights, Claude access and mouth timing on the final render. [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/main/README.md) [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/voice.py) [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/sfx.py) [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/lips.py) [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/toon.py) [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/check.py)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/sanskarprajapati/claude-2D-animation/commit/7a4483b8a42da8a548b5bb510c349a2e7f255b46)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Check image and voice rights, Claude access and mouth timing on the final render. [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/main/README.md) [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/voice.py) [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/sfx.py) [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/lips.py) [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/toon.py) [Source](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/check.py)

Check image and voice rights, Claude access and mouth timing on the final render. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/sanskarprajapati/claude-2D-animation/blob/main/README.md)
- [Complete software license](https://github.com/sanskarprajapati/claude-2D-animation/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/sanskarprajapati/claude-2D-animation/commit/7a4483b8a42da8a548b5bb510c349a2e7f255b46)
- [Source review of skills/2d-animation/scripts/voice.py](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/voice.py)
- [Source review of skills/2d-animation/scripts/sfx.py](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/sfx.py)
- [Source review of skills/2d-animation/scripts/lips.py](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/lips.py)
- [Source review of skills/2d-animation/scripts/toon.py](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/toon.py)
- [Source review of skills/2d-animation/scripts/check.py](https://github.com/sanskarprajapati/claude-2D-animation/blob/7a4483b8a42da8a548b5bb510c349a2e7f255b46/skills/2d-animation/scripts/check.py)
### BpyBridge · MIT

Compare two surface treatments under one fixed light.
An MCP agent can inspect a live Blender scene, build geometry and materials and review rendered previews.
Check Blender compatibility, model charges and local scene permissions before connecting an agent.

### Quality assessment: Quality unverified

Check Blender compatibility, model charges and local scene permissions before connecting an agent.

Scope: Compare two surface treatments under one fixed light.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/zainabid734/bpybridge/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/zainabid734/bpybridge/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Check Blender compatibility, model charges and local scene permissions before connecting an agent. [Source](https://github.com/zainabid734/bpybridge/blob/main/README.md) [Source](https://github.com/zainabid734/bpybridge/tree/0e6756c2fbbcfac2a2ebc6792f39573dfb814569)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/zainabid734/bpybridge/releases/tag/v0.2.0) [Source](https://github.com/zainabid734/bpybridge/commit/0e6756c2fbbcfac2a2ebc6792f39573dfb814569)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Check Blender compatibility, model charges and local scene permissions before connecting an agent. [Source](https://github.com/zainabid734/bpybridge/blob/main/README.md)

Check Blender compatibility, model charges and local scene permissions before connecting an agent. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/zainabid734/bpybridge/blob/main/README.md)
- [Complete software license](https://github.com/zainabid734/bpybridge/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/zainabid734/bpybridge/commit/0e6756c2fbbcfac2a2ebc6792f39573dfb814569)
- [Release notes for v0.2.0](https://github.com/zainabid734/bpybridge/releases/tag/v0.2.0)
- [Implementation at the reviewed revision](https://github.com/zainabid734/bpybridge/tree/0e6756c2fbbcfac2a2ebc6792f39573dfb814569)
### Dada Video Review · MIT

Flag an unwanted prop in a single frame and check the proposed change against the reference.
An MCP review workspace connects frame snapshots and bounding-box notes to AI agents for revision work.
Review snapshot access, client compatibility and frame accuracy on variable-rate sources.

### Quality assessment: Quality unverified

Review snapshot access, client compatibility and frame accuracy on variable-rate sources.

Scope: Flag an unwanted prop in a single frame and check the proposed change against the reference.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Review snapshot access, client compatibility and frame accuracy on variable-rate sources. [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/main/README.md) [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/hooks/auto-open-video.mjs) [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/build.mjs) [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/package.json) [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/src/app.ts) [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/src/app.html) [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/src/server.mjs)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/ccc414719618-dotcom/dada-video-review/commit/f72c0dd682e74bc614eedbd540c9a68c4880d81b)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Review snapshot access, client compatibility and frame accuracy on variable-rate sources. [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/main/README.md) [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/hooks/auto-open-video.mjs) [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/build.mjs) [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/package.json) [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/src/app.ts) [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/src/app.html) [Source](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/src/server.mjs)

Review snapshot access, client compatibility and frame accuracy on variable-rate sources. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/ccc414719618-dotcom/dada-video-review/blob/main/README.md)
- [Complete software license](https://github.com/ccc414719618-dotcom/dada-video-review/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/ccc414719618-dotcom/dada-video-review/commit/f72c0dd682e74bc614eedbd540c9a68c4880d81b)
- [Source review of hooks/auto-open-video.mjs](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/hooks/auto-open-video.mjs)
- [Source review of build.mjs](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/build.mjs)
- [Source review of package.json](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/package.json)
- [Source review of src/app.ts](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/src/app.ts)
- [Source review of src/app.html](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/src/app.html)
- [Source review of src/server.mjs](https://github.com/ccc414719618-dotcom/dada-video-review/blob/f72c0dd682e74bc614eedbd540c9a68c4880d81b/src/server.mjs)
### AI Blender Studio · GPL-3.0

Check continuity of a prop handoff from the master shot and a detail angle.
An image-capable agent reviews Blender renders and revises a scene from the same camera after a change.
Check local script permissions, Blender 4.5 LTS, Python 3.11 or later and model charges.

### Quality assessment: Quality unverified

Check local script permissions, Blender 4.5 LTS, Python 3.11 or later and model charges.

Scope: Check continuity of a prop handoff from the master shot and a detail angle.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Compared the complete GPL-3.0 text with the publisher reference, including redistribution, source, modification and disclaimer provisions. [Source](https://github.com/ch1209498273/ai-blender-studio/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/ch1209498273/ai-blender-studio/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Check local script permissions, Blender 4.5 LTS, Python 3.11 or later and model charges. [Source](https://github.com/ch1209498273/ai-blender-studio/blob/main/README.md) [Source](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/requirements.txt) [Source](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/ai-blender-studio/scripts/studio.py) [Source](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/ai-blender-studio/scripts/worker.py) [Source](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/ai-blender-studio/scripts/lantern.py) [Source](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/ai-blender-studio/scripts/delivery.py) [Source](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/blender-shot-review/scripts/review.py)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/ch1209498273/ai-blender-studio/releases/tag/v0.2.1) [Source](https://github.com/ch1209498273/ai-blender-studio/commit/512ed1fcff7fec3a338e2a134e55de3b343c519b)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Check local script permissions, Blender 4.5 LTS, Python 3.11 or later and model charges. [Source](https://github.com/ch1209498273/ai-blender-studio/blob/main/README.md) [Source](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/requirements.txt) [Source](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/ai-blender-studio/scripts/studio.py) [Source](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/ai-blender-studio/scripts/worker.py) [Source](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/ai-blender-studio/scripts/lantern.py) [Source](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/ai-blender-studio/scripts/delivery.py) [Source](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/blender-shot-review/scripts/review.py)

Check local script permissions, Blender 4.5 LTS, Python 3.11 or later and model charges. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/ch1209498273/ai-blender-studio/blob/main/README.md)
- [Complete software license](https://github.com/ch1209498273/ai-blender-studio/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/ch1209498273/ai-blender-studio/commit/512ed1fcff7fec3a338e2a134e55de3b343c519b)
- [Source review of requirements.txt](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/requirements.txt)
- [Source review of .agents/skills/ai-blender-studio/scripts/studio.py](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/ai-blender-studio/scripts/studio.py)
- [Source review of .agents/skills/ai-blender-studio/scripts/worker.py](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/ai-blender-studio/scripts/worker.py)
- [Source review of .agents/skills/ai-blender-studio/scripts/lantern.py](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/ai-blender-studio/scripts/lantern.py)
- [Source review of .agents/skills/ai-blender-studio/scripts/delivery.py](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/ai-blender-studio/scripts/delivery.py)
- [Source review of .agents/skills/blender-shot-review/scripts/review.py](https://github.com/ch1209498273/ai-blender-studio/blob/512ed1fcff7fec3a338e2a134e55de3b343c519b/.agents/skills/blender-shot-review/scripts/review.py)
- [Release notes for v0.2.1](https://github.com/ch1209498273/ai-blender-studio/releases/tag/v0.2.1)
### film-colorist · MIT

Compare skin tone continuity across a cut under mixed lighting.
An AI agent plans a shot-by-shot color grade that Python and FFmpeg can apply to the footage.
Confirm agent media access and inspect the grade on the intended display before export.

### Quality assessment: Quality unverified

Confirm agent media access and inspect the grade on the intended display before export.

Scope: Compare skin tone continuity across a cut under mixed lighting.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Dszae/film-colorist/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Confirm agent media access and inspect the grade on the intended display before export. [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/README.md) [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/render.py) [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/lut.py) [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/color.py) [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/match.py) [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/scopes.py)
- **Maintenance and support · documented:** Revision dated 2026-12-25. Ongoing support is unconfirmed. [Source](https://github.com/Dszae/film-colorist/commit/19a80ee9f1e64300e9d8f3152aa2fae7509316e2)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Confirm agent media access and inspect the grade on the intended display before export. [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/README.md) [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/render.py) [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/lut.py) [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/color.py) [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/match.py) [Source](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/scopes.py)

Confirm agent media access and inspect the grade on the intended display before export. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/README.md)
- [Complete software license](https://github.com/Dszae/film-colorist/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/Dszae/film-colorist/commit/19a80ee9f1e64300e9d8f3152aa2fae7509316e2)
- [Source review of skills/film-colorist/scripts/render.py](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/render.py)
- [Source review of skills/film-colorist/scripts/lut.py](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/lut.py)
- [Source review of skills/film-colorist/scripts/color.py](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/color.py)
- [Source review of skills/film-colorist/scripts/match.py](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/match.py)
- [Source review of skills/film-colorist/scripts/scopes.py](https://github.com/Dszae/film-colorist/blob/19a80ee9f1e64300e9d8f3152aa2fae7509316e2/skills/film-colorist/scripts/scopes.py)
### ComfyUI H3 Hourglass · GPL-3.0

Compare face detail and render time for the same wide shot.
A ComfyUI node uses fewer, larger tokens in the middle of MiniMax-H3 generation and returns to the original scale at the end.
Verify model rights, hardware needs and small-face detail under your own settings.

### Quality assessment: Quality unverified

Verify model rights, hardware needs and small-face detail under your own settings.

Scope: Compare face detail and render time for the same wide shot.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Reviewed the entire GPL-3.0 software license, including source and redistribution requirements, warranty and liability language and application appendix. Only formatting and links differ from the reference. [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Verify model rights, hardware needs and small-face detail under your own settings. [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/main/README.md) [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/nodes.py) [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/pyproject.toml) [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/__init__.py) [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/hourglass.py) [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/sized_attention.py)
- **Maintenance and support · documented:** Revision dated 2026-12-25. Ongoing support is unconfirmed. [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/commit/c7a72bd59ffe9d3a492064ad3442610e5423a6c4)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Verify model rights, hardware needs and small-face detail under your own settings. [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/main/README.md) [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/nodes.py) [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/pyproject.toml) [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/__init__.py) [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/hourglass.py) [Source](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/sized_attention.py)

Verify model rights, hardware needs and small-face detail under your own settings. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/main/README.md)
- [Complete software license](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/commit/c7a72bd59ffe9d3a492064ad3442610e5423a6c4)
- [Source review of nodes.py](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/nodes.py)
- [Source review of pyproject.toml](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/pyproject.toml)
- [Source review of __init__.py](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/__init__.py)
- [Source review of hourglass.py](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/hourglass.py)
- [Source review of sized_attention.py](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass/blob/c7a72bd59ffe9d3a492064ad3442610e5423a6c4/sized_attention.py)
### AI Cowriter for TYPO3 · GPL-3.0

Prepare a second language version of an exhibition page for human review.
The extension uses a configured language model to draft, revise and translate text within TYPO3.
Check nr_llm configuration, provider rates, translation quality and handling of unpublished copy.

### Quality assessment: Quality unverified

Check nr_llm configuration, provider rates, translation quality and handling of unpublished copy.

Scope: Prepare a second language version of an exhibition page for human review.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Reviewed the entire GPL-3.0 software license, including source and redistribution requirements, warranty and liability language and application appendix. Only formatting and links differ from the reference. [Source](https://github.com/lufox-digital/t3x-cowriter/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/lufox-digital/t3x-cowriter/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Check nr_llm configuration, provider rates, translation quality and handling of unpublished copy. [Source](https://github.com/lufox-digital/t3x-cowriter/blob/main/README.md) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/Resources/Public/JavaScript/Ckeditor/ImageDialog.js) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/package.json) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/.ddev/sql/seed-ollama.sql) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/Resources/Public/JavaScript/FormEngine/ImageFileControl.js) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/Resources/Public/JavaScript/Ckeditor/AIService.js) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/ext_tables.sql) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32/Classes/Controller/FieldSuggestionController.php) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32/Classes/Controller/ImageGenerationController.php) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32/Classes/Controller/InlineSuggestionController.php) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32/Classes/Domain/DTO/FieldSuggestionRequest.php)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/lufox-digital/t3x-cowriter/releases/tag/v3.28.13) [Source](https://github.com/lufox-digital/t3x-cowriter/commit/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Check nr_llm configuration, provider rates, translation quality and handling of unpublished copy. [Source](https://github.com/lufox-digital/t3x-cowriter/blob/main/README.md) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/Resources/Public/JavaScript/Ckeditor/ImageDialog.js) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/package.json) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/.ddev/sql/seed-ollama.sql) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/Resources/Public/JavaScript/FormEngine/ImageFileControl.js) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/Resources/Public/JavaScript/Ckeditor/AIService.js) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/ext_tables.sql) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32/Classes/Controller/FieldSuggestionController.php) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32/Classes/Controller/ImageGenerationController.php) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32/Classes/Controller/InlineSuggestionController.php) [Source](https://github.com/lufox-digital/t3x-cowriter/blob/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32/Classes/Domain/DTO/FieldSuggestionRequest.php)

Check nr_llm configuration, provider rates, translation quality and handling of unpublished copy. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/lufox-digital/t3x-cowriter/blob/main/README.md)
- [Complete software license](https://github.com/lufox-digital/t3x-cowriter/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/lufox-digital/t3x-cowriter/commit/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32)
- [Source review of Resources/Public/JavaScript/Ckeditor/ImageDialog.js](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/Resources/Public/JavaScript/Ckeditor/ImageDialog.js)
- [Source review of package.json](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/package.json)
- [Source review of .ddev/sql/seed-ollama.sql](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/.ddev/sql/seed-ollama.sql)
- [Source review of Resources/Public/JavaScript/FormEngine/ImageFileControl.js](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/Resources/Public/JavaScript/FormEngine/ImageFileControl.js)
- [Source review of Resources/Public/JavaScript/Ckeditor/AIService.js](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/Resources/Public/JavaScript/Ckeditor/AIService.js)
- [Source review of ext_tables.sql](https://github.com/lufox-digital/t3x-cowriter/blob/9a41b99c3c1c0cfe2ab22dc1672923b87087d97a/ext_tables.sql)
- [Source review of Classes/Controller/FieldSuggestionController.php](https://github.com/lufox-digital/t3x-cowriter/blob/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32/Classes/Controller/FieldSuggestionController.php)
- [Source review of Classes/Controller/ImageGenerationController.php](https://github.com/lufox-digital/t3x-cowriter/blob/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32/Classes/Controller/ImageGenerationController.php)
- [Source review of Classes/Controller/InlineSuggestionController.php](https://github.com/lufox-digital/t3x-cowriter/blob/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32/Classes/Controller/InlineSuggestionController.php)
- [Source review of Classes/Domain/DTO/FieldSuggestionRequest.php](https://github.com/lufox-digital/t3x-cowriter/blob/2dbfd6920d7fa9f4da4179fb45b5f3df55d97d32/Classes/Domain/DTO/FieldSuggestionRequest.php)
- [Release notes for v3.28.13](https://github.com/lufox-digital/t3x-cowriter/releases/tag/v3.28.13)
### Lumina Stage · MIT

Compare two backgrounds under the same moving camera.
The Gemini image interface generates a virtual set for lighting and camera work in a WebGL stage.
The publisher flags paid access for image generation. Verify current quotas, browser support and generated set rights.

### Quality assessment: Quality unverified

The publisher flags paid access for image generation. Verify current quotas, browser support and generated set rights.

Scope: Compare two backgrounds under the same moving camera.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/dazzbuilds/lumina-stage/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/dazzbuilds/lumina-stage/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. The publisher flags paid access for image generation. Verify current quotas, browser support and generated set rights. [Source](https://github.com/dazzbuilds/lumina-stage/blob/main/README.md) [Source](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/src/gemini.js) [Source](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/scripts/generate-set.mjs) [Source](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/package.json) [Source](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/src/studio/arena/render.ts) [Source](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/src/studio/sprite/stripGenerate.ts) [Source](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/src/studio/components/BlobImage.tsx)
- **Maintenance and support · documented:** Revision dated 2026-12-17. Ongoing support is unconfirmed. [Source](https://github.com/dazzbuilds/lumina-stage/commit/01128ca3be155518ac66362906be2d83ac1206ee)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** The publisher flags paid access for image generation. Verify current quotas, browser support and generated set rights. [Source](https://github.com/dazzbuilds/lumina-stage/blob/main/README.md) [Source](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/src/gemini.js) [Source](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/scripts/generate-set.mjs) [Source](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/package.json) [Source](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/src/studio/arena/render.ts) [Source](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/src/studio/sprite/stripGenerate.ts) [Source](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/src/studio/components/BlobImage.tsx)

The publisher flags paid access for image generation. Verify current quotas, browser support and generated set rights. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/dazzbuilds/lumina-stage/blob/main/README.md)
- [Complete software license](https://github.com/dazzbuilds/lumina-stage/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/dazzbuilds/lumina-stage/commit/01128ca3be155518ac66362906be2d83ac1206ee)
- [Source review of src/gemini.js](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/src/gemini.js)
- [Source review of scripts/generate-set.mjs](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/scripts/generate-set.mjs)
- [Source review of package.json](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/package.json)
- [Source review of src/studio/arena/render.ts](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/src/studio/arena/render.ts)
- [Source review of src/studio/sprite/stripGenerate.ts](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/src/studio/sprite/stripGenerate.ts)
- [Source review of src/studio/components/BlobImage.tsx](https://github.com/dazzbuilds/lumina-stage/blob/01128ca3be155518ac66362906be2d83ac1206ee/src/studio/components/BlobImage.tsx)
### Transcribe Tools for Magpie · MIT

Check caption breaks and word timings against a short interview.
A Magpie plugin uses Qwen3 ASR for timed subtitles and can refine wording with language model assistance.
Check recording consent, upstream service handling, rates and whether optimization changes proper names.

### Quality assessment: Quality unverified

Check recording consent, upstream service handling, rates and whether optimization changes proper names.

Scope: Check caption breaks and word timings against a short interview.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/yunqiasen/transcribe-tools/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/yunqiasen/transcribe-tools/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Check recording consent, upstream service handling, rates and whether optimization changes proper names. [Source](https://github.com/yunqiasen/transcribe-tools/blob/main/README.md) [Source](https://github.com/yunqiasen/transcribe-tools/blob/ca237b7b89569e112c36569e46c72cda8379b9b0/src/ai_probe.js) [Source](https://github.com/yunqiasen/transcribe-tools/blob/ca237b7b89569e112c36569e46c72cda8379b9b0/src/providers/bcut.js) [Source](https://github.com/yunqiasen/transcribe-tools/blob/ca237b7b89569e112c36569e46c72cda8379b9b0/package.json)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/yunqiasen/transcribe-tools/commit/ca237b7b89569e112c36569e46c72cda8379b9b0)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Check recording consent, upstream service handling, rates and whether optimization changes proper names. [Source](https://github.com/yunqiasen/transcribe-tools/blob/main/README.md) [Source](https://github.com/yunqiasen/transcribe-tools/blob/ca237b7b89569e112c36569e46c72cda8379b9b0/src/ai_probe.js) [Source](https://github.com/yunqiasen/transcribe-tools/blob/ca237b7b89569e112c36569e46c72cda8379b9b0/src/providers/bcut.js) [Source](https://github.com/yunqiasen/transcribe-tools/blob/ca237b7b89569e112c36569e46c72cda8379b9b0/package.json)

Check recording consent, upstream service handling, rates and whether optimization changes proper names. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/yunqiasen/transcribe-tools/blob/main/README.md)
- [Complete software license](https://github.com/yunqiasen/transcribe-tools/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/yunqiasen/transcribe-tools/commit/ca237b7b89569e112c36569e46c72cda8379b9b0)
- [Source review of src/ai_probe.js](https://github.com/yunqiasen/transcribe-tools/blob/ca237b7b89569e112c36569e46c72cda8379b9b0/src/ai_probe.js)
- [Source review of src/providers/bcut.js](https://github.com/yunqiasen/transcribe-tools/blob/ca237b7b89569e112c36569e46c72cda8379b9b0/src/providers/bcut.js)
- [Source review of package.json](https://github.com/yunqiasen/transcribe-tools/blob/ca237b7b89569e112c36569e46c72cda8379b9b0/package.json)
### Cut Pilot · MIT

Trim an original tutorial into a short demonstration and review the proposed cut points.
Claude uses a summary of speech, sounds and other events to plan cuts from a longer recording.
Separate the editor code from the tracking models, MIT and Apache notices and Claude costs. Verify local and shared data before editing.

### Quality assessment: Quality unverified

Separate the editor code from the tracking models, MIT and Apache notices and Claude costs. Verify local and shared data before editing.

Scope: Trim an original tutorial into a short demonstration and review the proposed cut points.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/EinfachGame/CutPilot/blob/main/LICENSE) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/modelle/LICENSE-vittrack.txt) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/modelle/LICENSE-yunet.txt)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/EinfachGame/CutPilot/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Separate the editor code from the tracking models, MIT and Apache notices and Claude costs. Verify local and shared data before editing. [Source](https://github.com/EinfachGame/CutPilot/blob/main/README.md) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/scripts/modell.py) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/programm/app.js) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/scripts/takt.py) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/programm/app.css) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/scripts/basis.py)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/EinfachGame/CutPilot/commit/2e8758233a48c2b05b1731d2f96ff7f7021efe5b)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Separate the editor code from the tracking models, MIT and Apache notices and Claude costs. Verify local and shared data before editing. [Source](https://github.com/EinfachGame/CutPilot/blob/main/README.md) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/scripts/modell.py) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/modelle/LICENSE-vittrack.txt) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/modelle/LICENSE-yunet.txt) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/programm/app.js) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/scripts/takt.py) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/programm/app.css) [Source](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/scripts/basis.py)

Separate the editor code from the tracking models, MIT and Apache notices and Claude costs. Verify local and shared data before editing. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/EinfachGame/CutPilot/blob/main/README.md)
- [Complete software license](https://github.com/EinfachGame/CutPilot/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/EinfachGame/CutPilot/commit/2e8758233a48c2b05b1731d2f96ff7f7021efe5b)
- [Source review of scripts/modell.py](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/scripts/modell.py)
- [Source review of modelle/LICENSE-vittrack.txt](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/modelle/LICENSE-vittrack.txt)
- [Source review of modelle/LICENSE-yunet.txt](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/modelle/LICENSE-yunet.txt)
- [Source review of programm/app.js](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/programm/app.js)
- [Source review of scripts/takt.py](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/scripts/takt.py)
- [Source review of programm/app.css](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/programm/app.css)
- [Source review of scripts/basis.py](https://github.com/EinfachGame/CutPilot/blob/2e8758233a48c2b05b1731d2f96ff7f7021efe5b/scripts/basis.py)
### Step Recorder · MIT

Turn a short software walkthrough into a captioned guide.
Whisper transcribes recorded narration on a Windows computer, and optional AI editing uses step text and screenshots to improve a tutorial.
The MIT project includes separately licensed Microsoft runtime components. Verify runtime redistribution and asset rights, and review screenshots before any hosted enhancement.

### Quality assessment: Quality unverified

The MIT project includes separately licensed Microsoft runtime components. Verify runtime redistribution and asset rights, and review screenshots before any hosted enhancement.

Scope: Turn a short software walkthrough into a captioned guide.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/main/LICENSE) [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/THIRD-PARTY-NOTICES.txt)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. The MIT project includes separately licensed Microsoft runtime components. Verify runtime redistribution and asset rights, and review screenshots before any hosted enhancement. [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/main/README.md) [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/src/StepRecorder/Ai.cs) [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/src/StepRecorder/Audio.cs) [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/src/StepRecorder/Model.cs) [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/demos/Promo-Video/render.mjs) [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/demos/Promo-Video/src/audio.ts)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/HarrisonAlexander/Step-Recorder/commit/457181985abd7995528122f71a2a8e560bcc8df1)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** The MIT project includes separately licensed Microsoft runtime components. Verify runtime redistribution and asset rights, and review screenshots before any hosted enhancement. [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/main/README.md) [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/src/StepRecorder/Ai.cs) [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/THIRD-PARTY-NOTICES.txt) [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/src/StepRecorder/Audio.cs) [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/src/StepRecorder/Model.cs) [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/demos/Promo-Video/render.mjs) [Source](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/demos/Promo-Video/src/audio.ts)

The MIT project includes separately licensed Microsoft runtime components. Verify runtime redistribution and asset rights, and review screenshots before any hosted enhancement. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/HarrisonAlexander/Step-Recorder/blob/main/README.md)
- [Complete software license](https://github.com/HarrisonAlexander/Step-Recorder/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/HarrisonAlexander/Step-Recorder/commit/457181985abd7995528122f71a2a8e560bcc8df1)
- [Source review of src/StepRecorder/Ai.cs](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/src/StepRecorder/Ai.cs)
- [Source review of THIRD-PARTY-NOTICES.txt](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/THIRD-PARTY-NOTICES.txt)
- [Source review of src/StepRecorder/Audio.cs](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/src/StepRecorder/Audio.cs)
- [Source review of src/StepRecorder/Model.cs](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/src/StepRecorder/Model.cs)
- [Source review of demos/Promo-Video/render.mjs](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/demos/Promo-Video/render.mjs)
- [Source review of demos/Promo-Video/src/audio.ts](https://github.com/HarrisonAlexander/Step-Recorder/blob/457181985abd7995528122f71a2a8e560bcc8df1/demos/Promo-Video/src/audio.ts)
### Siftora · GPL-3.0

Compare a machine-selected interview excerpt with the speaker's full explanation.
A local workflow transcribes speech with Whisper and selects short passages for vertical rendering with timed captions.
Check Ollama and Whisper downloads, remote endpoint settings, language support and editorial context.

### Quality assessment: Quality unverified

Check Ollama and Whisper downloads, remote endpoint settings, language support and editorial context.

Scope: Compare a machine-selected interview excerpt with the speaker's full explanation.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Reviewed the entire GPL-3.0 software license, including source and redistribution requirements, warranty and liability language and application appendix. Only formatting and links differ from the reference. [Source](https://github.com/Mohamedkrs/siftora/blob/main/LICENSE) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/.agents/skills/frontend-design/LICENSE.txt)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/Mohamedkrs/siftora/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Check Ollama and Whisper downloads, remote endpoint settings, language support and editorial context. [Source](https://github.com/Mohamedkrs/siftora/blob/main/README.md) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/src/main/localModels.ts) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/src/main/pipeline/render.ts) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/package.json) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/src/main/pipeline/transcribe.ts) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/scripts/engines/smoke-whisper.mjs) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/src/renderer/src/state/models.tsx)
- **Maintenance and support · documented:** Revision dated 2026-12-23. Ongoing support is unconfirmed. [Source](https://github.com/Mohamedkrs/siftora/releases/tag/v0.6.0) [Source](https://github.com/Mohamedkrs/siftora/commit/af43f977f3d80ddf27a63fcf6417d58b353785c0)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Check Ollama and Whisper downloads, remote endpoint settings, language support and editorial context. [Source](https://github.com/Mohamedkrs/siftora/blob/main/README.md) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/src/main/localModels.ts) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/src/main/pipeline/render.ts) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/package.json) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/src/main/pipeline/transcribe.ts) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/scripts/engines/smoke-whisper.mjs) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/src/renderer/src/state/models.tsx) [Source](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/.agents/skills/frontend-design/LICENSE.txt)

Check Ollama and Whisper downloads, remote endpoint settings, language support and editorial context. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/Mohamedkrs/siftora/blob/main/README.md)
- [Complete software license](https://github.com/Mohamedkrs/siftora/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/Mohamedkrs/siftora/commit/af43f977f3d80ddf27a63fcf6417d58b353785c0)
- [Source review of src/main/localModels.ts](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/src/main/localModels.ts)
- [Source review of src/main/pipeline/render.ts](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/src/main/pipeline/render.ts)
- [Source review of package.json](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/package.json)
- [Source review of src/main/pipeline/transcribe.ts](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/src/main/pipeline/transcribe.ts)
- [Source review of scripts/engines/smoke-whisper.mjs](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/scripts/engines/smoke-whisper.mjs)
- [Source review of src/renderer/src/state/models.tsx](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/src/renderer/src/state/models.tsx)
- [Source review of .agents/skills/frontend-design/LICENSE.txt](https://github.com/Mohamedkrs/siftora/blob/af43f977f3d80ddf27a63fcf6417d58b353785c0/.agents/skills/frontend-design/LICENSE.txt)
- [Release notes for v0.6.0](https://github.com/Mohamedkrs/siftora/releases/tag/v0.6.0)
### ReelSmith · MIT

Build an illustrated explanation of a studio process.
A coding agent plans a vertical short and coordinates the script, voice-over, timing and animated captions.
Verify the agent and voice backend, permissions for local files and the rights to supplied assets.

### Quality assessment: Quality unverified

Verify the agent and voice backend, permissions for local files and the rights to supplied assets.

Scope: Build an illustrated explanation of a studio process.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Verify the agent and voice backend, permissions for local files and the rights to supplied assets. [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/main/README.md) [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/tts.mjs) [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/audio.mjs) [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/render.mjs) [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/voices.mjs) [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/render_all.mjs)
- **Maintenance and support · documented:** Revision dated 2026-11-12. Ongoing support is unconfirmed. [Source](https://github.com/SoujanyaDasRoy/ReelSmith/commit/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Verify the agent and voice backend, permissions for local files and the rights to supplied assets. [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/main/README.md) [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/tts.mjs) [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/audio.mjs) [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/render.mjs) [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/voices.mjs) [Source](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/render_all.mjs)

Verify the agent and voice backend, permissions for local files and the rights to supplied assets. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/SoujanyaDasRoy/ReelSmith/blob/main/README.md)
- [Complete software license](https://github.com/SoujanyaDasRoy/ReelSmith/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/SoujanyaDasRoy/ReelSmith/commit/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6)
- [Source review of scripts/tts.mjs](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/tts.mjs)
- [Source review of scripts/audio.mjs](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/audio.mjs)
- [Source review of scripts/render.mjs](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/render.mjs)
- [Source review of scripts/voices.mjs](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/voices.mjs)
- [Source review of scripts/render_all.mjs](https://github.com/SoujanyaDasRoy/ReelSmith/blob/bcd2d8b50b0c603e7e183c5e6b18ec9164663fa6/scripts/render_all.mjs)
### DialogFix · MIT

Check whether a quiet line can be recovered without pumping the room tone.
An MDX separation model and a speech enhancement model help isolate and rebalance dialogue against a soundtrack.
Verify redistribution terms for the bundled community weights and compare ambience and voice fidelity after processing.

### Quality assessment: Quality unverified

Verify redistribution terms for the bundled community weights and compare ambience and voice fidelity after processing.

Scope: Check whether a quiet line can be recovered without pumping the room tone.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/main/LICENSE) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/THIRD_PARTY_NOTICES.md)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Verify redistribution terms for the bundled community weights and compare ambience and voice fidelity after processing. [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/main/README.md) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/core/audio_processor.py) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/gui/audio_settings_dialog.py) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/pyproject.toml) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/requirements.txt) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/app_cli.py) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/app_gui.py) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/gui/win_dnd.py)
- **Maintenance and support · documented:** Revision dated 2026-12-26. Ongoing support is unconfirmed. [Source](https://github.com/TheMiniatureGamer/dialogfix/commit/7b057879a01cc62be74b66adf2bf42121e52db64)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Verify redistribution terms for the bundled community weights and compare ambience and voice fidelity after processing. [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/main/README.md) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/core/audio_processor.py) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/THIRD_PARTY_NOTICES.md) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/gui/audio_settings_dialog.py) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/pyproject.toml) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/requirements.txt) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/app_cli.py) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/app_gui.py) [Source](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/gui/win_dnd.py)

Verify redistribution terms for the bundled community weights and compare ambience and voice fidelity after processing. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/TheMiniatureGamer/dialogfix/blob/main/README.md)
- [Complete software license](https://github.com/TheMiniatureGamer/dialogfix/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/TheMiniatureGamer/dialogfix/commit/7b057879a01cc62be74b66adf2bf42121e52db64)
- [Source review of core/audio_processor.py](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/core/audio_processor.py)
- [Source review of THIRD_PARTY_NOTICES.md](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/THIRD_PARTY_NOTICES.md)
- [Source review of gui/audio_settings_dialog.py](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/gui/audio_settings_dialog.py)
- [Source review of pyproject.toml](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/pyproject.toml)
- [Source review of requirements.txt](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/requirements.txt)
- [Source review of app_cli.py](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/app_cli.py)
- [Source review of app_gui.py](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/app_gui.py)
- [Source review of gui/win_dnd.py](https://github.com/TheMiniatureGamer/dialogfix/blob/7b057879a01cc62be74b66adf2bf42121e52db64/gui/win_dnd.py)
### Faceless Video Pipeline · MIT

Compare a spoken outline against draft documentary illustrations.
Kokoro supplies narration and an image generation step creates illustrations before FFmpeg assembles the shots.
Confirm image service access and charges, voice rights and which illustrations require factual correction.

### Quality assessment: Quality unverified

Confirm image service access and charges, voice rights and which illustrations require factual correction.

Scope: Compare a spoken outline against draft documentary illustrations.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Tufantudu/faceless-video-pipeline/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/Tufantudu/faceless-video-pipeline/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Confirm image service access and charges, voice rights and which illustrations require factual correction. [Source](https://github.com/Tufantudu/faceless-video-pipeline/blob/main/README.md) [Source](https://github.com/Tufantudu/faceless-video-pipeline/blob/0ef6d673e409a988923fe07ddd43c6296f0373de/gen_voice.py) [Source](https://github.com/Tufantudu/faceless-video-pipeline/blob/0ef6d673e409a988923fe07ddd43c6296f0373de/gen_images.py) [Source](https://github.com/Tufantudu/faceless-video-pipeline/blob/0ef6d673e409a988923fe07ddd43c6296f0373de/requirements.txt) [Source](https://github.com/Tufantudu/faceless-video-pipeline/blob/0ef6d673e409a988923fe07ddd43c6296f0373de/build_video.py)
- **Maintenance and support · documented:** Revision dated 2026-12-19. Ongoing support is unconfirmed. [Source](https://github.com/Tufantudu/faceless-video-pipeline/commit/0ef6d673e409a988923fe07ddd43c6296f0373de)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Confirm image service access and charges, voice rights and which illustrations require factual correction. [Source](https://github.com/Tufantudu/faceless-video-pipeline/blob/main/README.md) [Source](https://github.com/Tufantudu/faceless-video-pipeline/blob/0ef6d673e409a988923fe07ddd43c6296f0373de/gen_voice.py) [Source](https://github.com/Tufantudu/faceless-video-pipeline/blob/0ef6d673e409a988923fe07ddd43c6296f0373de/gen_images.py) [Source](https://github.com/Tufantudu/faceless-video-pipeline/blob/0ef6d673e409a988923fe07ddd43c6296f0373de/requirements.txt) [Source](https://github.com/Tufantudu/faceless-video-pipeline/blob/0ef6d673e409a988923fe07ddd43c6296f0373de/build_video.py)

Confirm image service access and charges, voice rights and which illustrations require factual correction. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/Tufantudu/faceless-video-pipeline/blob/main/README.md)
- [Complete software license](https://github.com/Tufantudu/faceless-video-pipeline/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/Tufantudu/faceless-video-pipeline/commit/0ef6d673e409a988923fe07ddd43c6296f0373de)
- [Source review of gen_voice.py](https://github.com/Tufantudu/faceless-video-pipeline/blob/0ef6d673e409a988923fe07ddd43c6296f0373de/gen_voice.py)
- [Source review of gen_images.py](https://github.com/Tufantudu/faceless-video-pipeline/blob/0ef6d673e409a988923fe07ddd43c6296f0373de/gen_images.py)
- [Source review of requirements.txt](https://github.com/Tufantudu/faceless-video-pipeline/blob/0ef6d673e409a988923fe07ddd43c6296f0373de/requirements.txt)
- [Source review of build_video.py](https://github.com/Tufantudu/faceless-video-pipeline/blob/0ef6d673e409a988923fe07ddd43c6296f0373de/build_video.py)
### ShortsFactory · MIT

Review comic timing and language in a script-only pass.
Gemini drafts and validates a Hindi comedy script and scene data for animated talking objects.
Verify hosted model costs, voice terms and human review of the dialogue before rendering.

### Quality assessment: Quality unverified

Verify hosted model costs, voice terms and human review of the dialogue before rendering.

Scope: Review comic timing and language in a script-only pass.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/Vedh28/ShortsFactory/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/Vedh28/ShortsFactory/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Verify hosted model costs, voice terms and human review of the dialogue before rendering. [Source](https://github.com/Vedh28/ShortsFactory/blob/main/README.md) [Source](https://github.com/Vedh28/ShortsFactory/blob/9ff471e9f770dbb28982d6485e347266d237c923/shorts_maker.py) [Source](https://github.com/Vedh28/ShortsFactory/blob/9ff471e9f770dbb28982d6485e347266d237c923/setup_daily_task.ps1) [Source](https://github.com/Vedh28/ShortsFactory/blob/9ff471e9f770dbb28982d6485e347266d237c923/requirements.txt)
- **Maintenance and support · documented:** Revision dated 2026-11-15. Ongoing support is unconfirmed. [Source](https://github.com/Vedh28/ShortsFactory/commit/9ff471e9f770dbb28982d6485e347266d237c923)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Verify hosted model costs, voice terms and human review of the dialogue before rendering. [Source](https://github.com/Vedh28/ShortsFactory/blob/main/README.md) [Source](https://github.com/Vedh28/ShortsFactory/blob/9ff471e9f770dbb28982d6485e347266d237c923/shorts_maker.py) [Source](https://github.com/Vedh28/ShortsFactory/blob/9ff471e9f770dbb28982d6485e347266d237c923/setup_daily_task.ps1) [Source](https://github.com/Vedh28/ShortsFactory/blob/9ff471e9f770dbb28982d6485e347266d237c923/requirements.txt)

Verify hosted model costs, voice terms and human review of the dialogue before rendering. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/Vedh28/ShortsFactory/blob/main/README.md)
- [Complete software license](https://github.com/Vedh28/ShortsFactory/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/Vedh28/ShortsFactory/commit/9ff471e9f770dbb28982d6485e347266d237c923)
- [Source review of shorts_maker.py](https://github.com/Vedh28/ShortsFactory/blob/9ff471e9f770dbb28982d6485e347266d237c923/shorts_maker.py)
- [Source review of setup_daily_task.ps1](https://github.com/Vedh28/ShortsFactory/blob/9ff471e9f770dbb28982d6485e347266d237c923/setup_daily_task.ps1)
- [Source review of requirements.txt](https://github.com/Vedh28/ShortsFactory/blob/9ff471e9f770dbb28982d6485e347266d237c923/requirements.txt)
### Leap provider for the AI SDK · MIT

Prototype paired still and motion studies with the same design brief.
A provider adapter exposes Leap image and video generation to applications using the Vercel AI SDK.
The adapter's MIT terms are separate from service access, generation fees and model output rights.

### Quality assessment: Quality unverified

The adapter's MIT terms are separate from service access, generation fees and model output rights.

Scope: Prototype paired still and motion studies with the same design brief.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. The adapter's MIT terms are separate from service access, generation fees and model output rights. [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/main/README.md) [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/leap-provider.ts) [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/leap-image-model.ts) [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/package.json) [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/leap-video-model.ts) [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/index.ts) [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/input.ts)
- **Maintenance and support · documented:** Revision dated 2026-12-25. Ongoing support is unconfirmed. [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/commit/93fc6f51a3fe457067949e3c0dcc52d299ab6c15)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** The adapter's MIT terms are separate from service access, generation fees and model output rights. [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/main/README.md) [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/leap-provider.ts) [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/leap-image-model.ts) [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/package.json) [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/leap-video-model.ts) [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/index.ts) [Source](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/input.ts)

The adapter's MIT terms are separate from service access, generation fees and model output rights. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/main/README.md)
- [Complete software license](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/fuen-inc/leap-ai-sdk-provider/commit/93fc6f51a3fe457067949e3c0dcc52d299ab6c15)
- [Source review of src/leap-provider.ts](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/leap-provider.ts)
- [Source review of src/leap-image-model.ts](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/leap-image-model.ts)
- [Source review of package.json](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/package.json)
- [Source review of src/leap-video-model.ts](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/leap-video-model.ts)
- [Source review of src/index.ts](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/index.ts)
- [Source review of src/input.ts](https://github.com/fuen-inc/leap-ai-sdk-provider/blob/93fc6f51a3fe457067949e3c0dcc52d299ab6c15/src/input.ts)
### Clipcraft · MIT

Find a compact highlight in an interview you recorded and check the surrounding context.
Faster-Whisper creates transcripts and optional language model scoring ranks passages for vertical captioned edits.
Confirm inference settings, any text sent to a provider and the framing of captions in the rendered crop.

### Quality assessment: Quality unverified

Confirm inference settings, any text sent to a provider and the framing of captions in the rendered crop.

Scope: Find a compact highlight in an interview you recorded and check the surrounding context.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/main/LICENSE)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. Confirm inference settings, any text sent to a provider and the framing of captions in the rendered crop. [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/main/README.md) [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/core/llm.py) [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/core/renderer.py) [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/requirements.txt) [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/core/captions_yt.py) [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/core/transcriber.py) [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/server.py)
- **Maintenance and support · documented:** Revision dated 2026-11-21. Ongoing support is unconfirmed. [Source](https://github.com/saiyam-jain-dev/clipcraft/commit/fecc7351f3831148fec0e6ae8ba7897190192d0a)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** Confirm inference settings, any text sent to a provider and the framing of captions in the rendered crop. [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/main/README.md) [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/core/llm.py) [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/core/renderer.py) [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/requirements.txt) [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/core/captions_yt.py) [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/core/transcriber.py) [Source](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/server.py)

Confirm inference settings, any text sent to a provider and the framing of captions in the rendered crop. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/saiyam-jain-dev/clipcraft/blob/main/README.md)
- [Complete software license](https://github.com/saiyam-jain-dev/clipcraft/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/saiyam-jain-dev/clipcraft/commit/fecc7351f3831148fec0e6ae8ba7897190192d0a)
- [Source review of core/llm.py](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/core/llm.py)
- [Source review of core/renderer.py](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/core/renderer.py)
- [Source review of requirements.txt](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/requirements.txt)
- [Source review of core/captions_yt.py](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/core/captions_yt.py)
- [Source review of core/transcriber.py](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/core/transcriber.py)
- [Source review of server.py](https://github.com/saiyam-jain-dev/clipcraft/blob/fecc7351f3831148fec0e6ae8ba7897190192d0a/server.py)
### NovelAI Image MCP · MIT

Try a small background change in a storyboard panel and inspect the mask edge.
An MCP adapter connects an agent to NovelAI image generation and inpainting for illustration revisions.
The hosted service requires separate access and usage terms. Review client permissions, charges and edge artifacts.

### Quality assessment: Quality unverified

The hosted service requires separate access and usage terms. Review client permissions, charges and edge artifacts.

Scope: Try a small background change in a storyboard panel and inspect the mask edge.

Evidence checked: 2026-12-26. No local execution implied.

- **Open-source software license · verified:** Read and compared the complete MIT grant, its copyright and permission notice condition, warranty disclaimer and liability limits. Separate models and other assets need their own terms. [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/main/LICENSE) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/docs/LICENSE) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/LICENSE) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/docs/source/about/license.md) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/docs/source/ja/about/license.md) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/docs/source/zh/about/license.md)
- **Creative results · unknown:** Independent output evaluation is unknown. [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/main/README.md)
- **Reproducible setup · unknown:** Installation and end-to-end reproduction remain open. The hosted service requires separate access and usage terms. Review client permissions, charges and edge artifacts. [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/main/README.md) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/mcp_server.py) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/src/novelai_image_mcp/mcp_auth.py) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/package.json) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/pyproject.toml) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/src/novelai_image_mcp/nai/models.py) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/src/novelai_image_mcp/tools/generate.py) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/src/novelai_image_mcp/cli.py)
- **Maintenance and support · documented:** Revision dated 2026-12-25. Ongoing support is unconfirmed. [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/releases/tag/v0.9.2) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/commit/68115570c874b8ade583f67d7ceb955d6c9ce6f7)
- **Independent use · unknown:** Independent use is unconfirmed.
- **Models, services and costs · unknown:** The hosted service requires separate access and usage terms. Review client permissions, charges and edge artifacts. [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/main/README.md) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/mcp_server.py) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/docs/LICENSE) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/LICENSE) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/src/novelai_image_mcp/mcp_auth.py) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/package.json) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/pyproject.toml) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/src/novelai_image_mcp/nai/models.py) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/src/novelai_image_mcp/tools/generate.py) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/src/novelai_image_mcp/cli.py) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/docs/source/about/license.md) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/docs/source/ja/about/license.md) [Source](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/docs/source/zh/about/license.md)

The hosted service requires separate access and usage terms. Review client permissions, charges and edge artifacts. Source review only. We did not install or run it.

- [Official project documentation](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/main/README.md)
- [Complete software license](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/main/LICENSE)
- [Reviewed source revision](https://github.com/xinvxueyuan/NovelAI-Image-MCP/commit/68115570c874b8ade583f67d7ceb955d6c9ce6f7)
- [Source review of apps/server/mcp_server.py](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/mcp_server.py)
- [Source review of apps/docs/LICENSE](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/docs/LICENSE)
- [Source review of apps/server/LICENSE](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/LICENSE)
- [Source review of apps/server/src/novelai_image_mcp/mcp_auth.py](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/src/novelai_image_mcp/mcp_auth.py)
- [Source review of package.json](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/package.json)
- [Source review of pyproject.toml](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/pyproject.toml)
- [Source review of apps/server/src/novelai_image_mcp/nai/models.py](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/src/novelai_image_mcp/nai/models.py)
- [Source review of apps/server/src/novelai_image_mcp/tools/generate.py](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/src/novelai_image_mcp/tools/generate.py)
- [Source review of apps/server/src/novelai_image_mcp/cli.py](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/server/src/novelai_image_mcp/cli.py)
- [Source review of apps/docs/source/about/license.md](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/docs/source/about/license.md)
- [Source review of apps/docs/source/ja/about/license.md](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/docs/source/ja/about/license.md)
- [Source review of apps/docs/source/zh/about/license.md](https://github.com/xinvxueyuan/NovelAI-Image-MCP/blob/68115570c874b8ade583f67d7ceb955d6c9ce6f7/apps/docs/source/zh/about/license.md)
- [Release notes for v0.9.2](https://github.com/xinvxueyuan/NovelAI-Image-MCP/releases/tag/v0.9.2)

Source collection completed: 2026-12-26T16:55:22.334140+00:00
Search is a bounded sample. Stars and recent pushes are discovery signals, not verified quality or meaningful upgrades.
