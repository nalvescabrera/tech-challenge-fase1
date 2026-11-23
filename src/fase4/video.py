
"""Análise experimental de vídeo com OpenCV e MediaPipe Pose Tasks."""

from pathlib import Path

import cv2
import mediapipe as mp

PROJECT_ROOT = Path(__file__).resolve().parents[2]
POSE_MODEL_PATH = PROJECT_ROOT / "models" / "pose_landmarker_lite.task"


def analyze_video(video_path: str, use_pose: bool = True) -> dict:
    path = Path(video_path)

    if not path.is_file():
        raise FileNotFoundError(path)

    pose_landmarker = None
    pose_available = False

    if use_pose:
        if not POSE_MODEL_PATH.is_file():
            raise FileNotFoundError(
                f"Modelo MediaPipe não encontrado: {POSE_MODEL_PATH}"
            )

        try:
            options = mp.tasks.vision.PoseLandmarkerOptions(
                base_options=mp.tasks.BaseOptions(
                    model_asset_path=str(POSE_MODEL_PATH)
                ),
                running_mode=mp.tasks.vision.RunningMode.VIDEO,
                num_poses=1,
                min_pose_detection_confidence=0.5,
                min_pose_presence_confidence=0.5,
                min_tracking_confidence=0.5,
            )

            pose_landmarker = (
                mp.tasks.vision.PoseLandmarker.create_from_options(options)
            )
            pose_available = True

        except Exception as exc:
            raise RuntimeError(
                f"Não foi possível inicializar o MediaPipe Pose: {exc}"
            ) from exc

    cap = cv2.VideoCapture(str(path))

    if not cap.isOpened():
        if pose_landmarker:
            pose_landmarker.close()
        raise ValueError(
            "Não foi possível abrir o vídeo. Verifique o formato e o arquivo."
        )

    fps = float(cap.get(cv2.CAP_PROP_FPS) or 0)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)

    previous = None
    motion_values = []
    pose_frames = 0
    pose_landmark_counts = []
    processed = 0

    try:
        while True:
            ok, frame = cap.read()

            if not ok:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.resize(gray, (320, 240))

            if previous is not None:
                motion_values.append(
                    float(cv2.absdiff(previous, gray).mean())
                )

            previous = gray

            if pose_landmarker is not None:
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

                mp_image = mp.Image(
                    image_format=mp.ImageFormat.SRGB,
                    data=rgb,
                )

                frame_fps = fps if fps > 0 else 30.0
                timestamp_ms = int(processed * 1000 / frame_fps)

                result = pose_landmarker.detect_for_video(
                    mp_image,
                    timestamp_ms,
                )

                if result.pose_landmarks:
                    pose_frames += 1
                    pose_landmark_counts.append(
                        len(result.pose_landmarks[0])
                    )

            processed += 1

    finally:
        cap.release()

        if pose_landmarker is not None:
            pose_landmarker.close()

    mean_motion = (
        sum(motion_values) / len(motion_values)
        if motion_values else 0.0
    )

    variance = (
        sum((x - mean_motion) ** 2 for x in motion_values)
        / len(motion_values)
        if motion_values else 0.0
    )

    std_motion = variance ** 0.5

    events = []

    if mean_motion > 18 or std_motion > 12:
        events.append(
            "Variação elevada de movimento; revisar o vídeo manualmente"
        )

    return {
        "file": path.name,
        "frames_processed": processed,
        "fps": fps,
        "duration_seconds": (
            frame_count / fps if fps > 0 else None
        ),
        "mean_frame_motion": round(mean_motion, 3),
        "motion_std": round(std_motion, 3),
        "events": events,
        "pose_analysis": {
            "available": pose_available,
            "frames_with_detected_pose": pose_frames,
            "landmark_count_mean": (
                sum(pose_landmark_counts) / len(pose_landmark_counts)
                if pose_landmark_counts else None
            ),
        },
        "method": (
            "OpenCV frame difference"
            + (" + MediaPipe Pose Tasks" if pose_available else "")
        ),
        "limitations": (
            "Indicadores experimentais; não identificam falhas clínicas, "
            "risco cirúrgico ou diagnóstico."
        ),
    }
