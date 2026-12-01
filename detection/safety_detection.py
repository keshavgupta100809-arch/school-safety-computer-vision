
import cv2

def detect_people(image):
    """
    Detect people in an authorized demo image.
    Returns a count, not personal identities.
    """

    if image is None:
        return {"error": "Invalid image"}

    hog = cv2.HOGDescriptor()
    hog.setSVMDetector(
        cv2.HOGDescriptor_getDefaultPeopleDetector()
    )

    boxes, weights = hog.detectMultiScale(
        image,
        winStride=(8, 8),
        padding=(8, 8),
        scale=1.05
    )

    return {
        "people_detected": len(boxes)
      
  }
