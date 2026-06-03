# A library for generating QR codes using the built-in zxing library.
# No external libraries are needed.

# Import necessary Java classes from Ignition's environment
from java.io import ByteArrayOutputStream
from java.util import HashMap
from java.awt.image import BufferedImage
from javax.imageio import ImageIO
from com.google.zxing import BarcodeFormat, EncodeHintType, MultiFormatWriter
from java.awt import Color
from java.util import Base64


def generateQrCode(code, width, height, version=-1):
    """
    Generates a QR code for the given `code` as a java.awt.image.BufferedImage.
    This is the core function, retained from the original script.
    
    Args:
        code (str): The data to encode.
        width (int): The desired image width in pixels.
        height (int): The desired image height in pixels.
        version (int): The QR code version. -1 for automatic.
        
    Returns:
        java.awt.image.BufferedImage: The generated QR code image, or None on error.
    """
    hints = HashMap()
    
    if version != -1:
        hints.put(EncodeHintType.QR_VERSION, version)

    mfw = MultiFormatWriter()
    
    try:
        bitMatrix = mfw.encode(
            code, 
            BarcodeFormat.QR_CODE, 
            width, 
            height, 
            hints
        )
        
        # Create an image from the bitMatrix
        img = BufferedImage(width, height, BufferedImage.TYPE_INT_RGB)
        
        # Manually create the image pixel by pixel (as in the original code)
        # This can be slow for large images, but is functionally correct.
        for x in range(width):
            for y in range(height):
                if bitMatrix.get(x, y):
                    img.setRGB(x, y, Color.BLACK.getRGB())
                else:
                    img.setRGB(x, y, Color.WHITE.getRGB())
                    
        return img
        
    except Exception as e:
        # Using a logger is better practice in a gateway script
        system.util.getLogger("barcodeUtils").error("Error generating QR code: " + str(e))
        return None

def generateQrCodeForPerspective(data, width=200, height=200):
    """
    Generates a QR code and returns it as a Base64 data URI for direct use
    in a Perspective Image component's 'source' property.
    
    Args:
        data (str): The string data to be encoded into the QR code.
        width (int): The desired image width in pixels.
        height (int): The desired image height in pixels.
        
    Returns:
        str: A data URI string (e.g., "data:image/png;base64,..."), or None on error.
    """
    if not data:
        return None
    
    # 1. Generate the core Java image object
    qr_img = generateQrCode(str(data), width, height)
    
    if qr_img is None:
        return None
        
    try:
        # 2. Write the image to an in-memory byte array
        baos = ByteArrayOutputStream()
        ImageIO.write(qr_img, "png", baos) # Use PNG for better quality than JPEG for QR codes
        image_bytes = baos.toByteArray()
        baos.close()
        
        # 3. Encode the byte array into a Base64 string
        # Using Java's Base64 encoder is robust in Jython
        encoded_string = Base64.getEncoder().encodeToString(image_bytes)
        
        # 4. Format as a data URI and return
        return "data:image/png;base64," + encoded_string
        
    except Exception as e:
        system.util.getLogger("barcodeUtils").error("Error encoding QR code to Base64: " + str(e))
        return None