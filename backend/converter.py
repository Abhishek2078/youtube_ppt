import img2pdf
from pptx import Presentation
from pptx.util import Inches
import os

def create_pdf(image_paths, output_path):
    with open(output_path, "wb") as f:
        f.write(img2pdf.convert(image_paths))
    return output_path

def create_ppt(image_paths, output_path):
    prs = Presentation()
    # Set slide size to 16:9
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    for image_path in image_paths:
        blank_slide_layout = prs.slide_layouts[6]
        slide = prs.slides.add_slide(blank_slide_layout)
        
        # Add image to slide, fitting it to the slide size
        slide.shapes.add_picture(image_path, 0, 0, width=prs.slide_width, height=prs.slide_height)
        
    prs.save(output_path)
    return output_path
