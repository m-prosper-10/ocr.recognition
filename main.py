import cv2
import argparse
import os
from src.detect import detect_plate
from src.align import align_plate
from src.ocr import extract_text
from src.validate import validate_plate
from src.temporal import TemporalFilter
from src.camera import Camera

def main():
    parser = argparse.ArgumentParser(description="OCR Number Plate Recognition")
    parser.add_argument("--source", type=str, default="0", help="Camera index or path to video/image file")
    parser.add_argument("--save", action="store_true", help="Save results to data/plates")
    args = parser.parse_args()

    # Determine source
    try:
        source = int(args.source)
    except ValueError:
        source = args.source

    cam = Camera(source=source)
    t_filter = TemporalFilter(window_size=10)

    print("Starting OCR Pipeline. Press 'q' to quit.")

    while True:
        frame = cam.get_frame()
        if frame is None:
            break

        # 1. Detect
        plate_img, coords = detect_plate(frame)
        
        if plate_img is not None:
            x, y, w, h = coords
            
            # 2. Align & Enhance
            processed = align_plate(plate_img)
            
            # 3. OCR
            raw_text = extract_text(processed)
            
            # 4. Validate
            valid_text = validate_plate(raw_text)
            
            # 5. Temporal Filtering
            final_text = t_filter.update(valid_text)

            if final_text:
                # Draw results on frame
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(frame, final_text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
                
                print(f"Detected Plate: {final_text}")

                if args.save:
                    save_path = f"data/plates/{final_text}.jpg"
                    if not os.path.exists(save_path):
                        cv2.imwrite(save_path, plate_img)

        # Show frame
        cv2.imshow("Number Plate Recognition", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
