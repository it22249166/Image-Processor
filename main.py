
# import tkinter as tk
# from tkinter import ttk, filedialog, messagebox
# from PIL import Image, ImageTk, ImageOps, ImageDraw
# import os
# import numpy as np
# import subprocess
# import sys
# from pathlib import Path


# # Try a PySide6-based file picker as a hybrid approach to avoid Tk's macOS file dialog bugs.
# def pick_file_with_pyside():
#     """Return a selected file path using PySide6's QFileDialog, or None if PySide6 isn't available or canceled.
#     This creates a short-lived QApplication if needed and returns the chosen path string.
#     """
#     try:
#         from PySide6.QtWidgets import QApplication, QFileDialog
#     except Exception:
#         return None

#     app = QApplication.instance()
#     created_app = False
#     if app is None:
#         app = QApplication([])
#         created_app = True

#     try:
#         # Use native dialog where possible; filter for common image types.
#         dialog_filter = "Images (*.png *.jpg *.jpeg);;All Files (*)"
#         file_path, _ = QFileDialog.getOpenFileName(None, "Open Image", "", dialog_filter)
#     except Exception:
#         file_path = None

#     # If we created a temporary QApplication, clean it up.
#     if created_app:
#         try:
#             app.quit()
#         except Exception:
#             pass

#     return file_path


# # Global variables
# img = None
# original_img = None  # To store the original image
# img_history = []  # To store the image history for undo functionality
# cropping = False
# crop_rectangle = None  # To hold the cropping rectangle
# start_x, start_y = 0, 0  # Starting coordinates for cropping

# # Function to run other scripts
# def _run_script(script_name):
#     script_path = Path(__file__).parent / script_name
#     if not script_path.exists():
#         messagebox.showerror('Error', f"Script not found: {script_path}")
#         return
#     try:
#         # Launch in a new process so the main window stays responsive
#         subprocess.Popen([sys.executable, str(script_path)])
#     except Exception as e:
#         messagebox.showerror('Error', f'Failed to launch {script_name}: {e}')


# # Function to open Advanced Options window
# def open_advanced_options():
#     # Note: If advanced_options.py is not in the same directory, this will fail.
#     # We are keeping the original functionality intact.
#     _run_script('advanced_options.py')

# # Function to update the canvas content (displays the image)
# def update_canvas():
#     global img, tk_img, canvas_right
#     if img:
#         # Prepare the image for display
#         # Resize image to fit the canvas while maintaining aspect ratio
#         canvas_width = canvas_right.winfo_width() - 20 # Subtract padding
#         canvas_height = canvas_right.winfo_height() - 20 # Subtract padding
        
#         if canvas_width <= 0 or canvas_height <= 0:
#             # Handle case where window is not fully visible/sized yet
#             return

#         img_width, img_height = img.size
        
#         # Calculate new dimensions
#         ratio_w = canvas_width / img_width
#         ratio_h = canvas_height / img_height
#         ratio = min(ratio_w, ratio_h)
        
#         new_width = int(img_width * ratio)
#         new_height = int(img_height * ratio)

#         # Ensure the image fits within the bounds and is not too small
#         if new_width > 0 and new_height > 0:
#             display_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
#             tk_img = ImageTk.PhotoImage(display_img)
            
#             # Clear previous content on canvas
#             canvas_right.delete("all")
            
#             # Center the image on the canvas
#             center_x = canvas_right.winfo_width() / 2
#             center_y = canvas_right.winfo_height() / 2
            
#             canvas_right.create_image(center_x, center_y, image=tk_img, anchor='center', tags="current_image")
#             canvas_right.image = tk_img # Keep a reference

# # Function to upload an image
# def upload_image():
#     global img, original_img, img_history
    
#     file_path = pick_file_with_pyside()
#     if file_path is None:
#         # Fallback to tkinter dialog if PySide6 failed or is not installed
#         file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.gif")])

#     if file_path:
#         try:
#             # Ensure image is loaded in a usable format (RGB is generally safe)
#             new_img = Image.open(file_path).convert("RGB")
#             original_img = new_img.copy()
#             img = new_img.copy()
#             img_history = [img.copy()]  # Start history with the uploaded image
#             update_canvas()
#         except Exception as e:
#             messagebox.showerror("Error", f"Failed to load image: {e}")

# # Function to push current image state to history
# def push_history():
#     global img, img_history
#     if img:
#         img_history.append(img.copy())
#         # Keep history size reasonable (e.g., last 10 steps)
#         if len(img_history) > 10:
#             img_history.pop(0)

# # Function for undo operation
# def undo_last_action():
#     global img, img_history
#     if len(img_history) > 1:
#         # Remove current state and revert to the previous one
#         img_history.pop()
#         img = img_history[-1].copy()
#         update_canvas()
#     elif len(img_history) == 1:
#         messagebox.showinfo("Info", "This is the original image. Cannot undo further.")
#     else:
#         messagebox.showwarning("Warning", "No image actions to undo.")

# # Function to apply Grayscale
# def convert_grayscale():
#     global img
#     if img:
#         push_history()
#         img = ImageOps.grayscale(img)
#         update_canvas()
#     else:
#         messagebox.showwarning("Warning", "No image loaded")

# # Function to rotate the image
# def rotate_image():
#     global img
#     if img:
#         push_history()
#         img = img.rotate(90, expand=True) # Rotate 90 degrees clockwise
#         update_canvas()
#     else:
#         messagebox.showwarning("Warning", "No image loaded")

# # Function to flip the image
# def flip_image():
#     global img
#     flip_direction = flip_var.get()
#     if img:
#         push_history()
#         if flip_direction == "Horizontal":
#             img = ImageOps.mirror(img) # Flip horizontally
#         elif flip_direction == "Vertical":
#             img = ImageOps.flip(img) # Flip vertically
#         update_canvas()
#     else:
#         messagebox.showwarning("Warning", "No image loaded")

# # Function to invert the image colors
# def invert_image():
#     global img
#     if img:
#         push_history()
#         # Invert colors using ImageOps
#         img = ImageOps.invert(img)
#         update_canvas()
#     else:
#         messagebox.showwarning("Warning", "No image loaded")

# # Function to reset the image to the original
# def reset_image():
#     global img, original_img, img_history
#     if original_img:
#         img = original_img.copy()
#         img_history = [img.copy()] # Reset history
#         update_canvas()
#     else:
#         messagebox.showwarning("Warning", "No original image saved to reset to.")

# # Function to view image properties
# def view_image_properties():
#     if img:
#         properties = f"""
#         Format: {img.format}
#         Mode: {img.mode}
#         Size (W x H): {img.size[0]} x {img.size[1]} pixels
#         Pixel Count: {img.size[0] * img.size[1]}
#         """
#         messagebox.showinfo("Image Properties", properties)
#     else:
#         messagebox.showwarning("Warning", "No image loaded")

# # --- Histogram Function ---
# def view_histogram():
#     global img
#     if not img:
#         messagebox.showwarning("Warning", "No image loaded to display histogram.")
#         return

#     # Create a new Toplevel window for the histogram
#     histo_window = tk.Toplevel(root)
#     histo_window.title("Image Histogram")
    
#     try:
#         # Check image mode and calculate histogram
#         h = img.histogram()
#     except ValueError:
#         messagebox.showerror("Error", "Could not calculate histogram for the current image format.")
#         return

#     # Histogram plotting parameters
#     HISTO_WIDTH = 512
#     HISTO_HEIGHT = 200
#     PADDING = 5
    
#     # Determine the maximum count across all channels for normalization
#     try:
#         max_count = max(h)
#     except ValueError: # Handle empty histogram list
#         max_count = 1 
    
#     # Create the blank histogram plot image
#     histo_img = Image.new('RGB', (HISTO_WIDTH, HISTO_HEIGHT), color='white')
#     draw = ImageDraw.Draw(histo_img)
    
#     # Colors for RGB channels
#     colors = ['red', 'green', 'blue']
    
#     # Draw axes
#     draw.line((PADDING, HISTO_HEIGHT - PADDING, HISTO_WIDTH - PADDING, HISTO_HEIGHT - PADDING), fill='gray', width=1) # X-axis
#     draw.line((PADDING, PADDING, PADDING, HISTO_HEIGHT - PADDING), fill='gray', width=1) # Y-axis
    
#     # Scale factors
#     x_scale = (HISTO_WIDTH - 2 * PADDING) / 256
#     y_scale = (HISTO_HEIGHT - 2 * PADDING) / max_count
    
#     # Check if image is RGB (3 channels) or Grayscale (1 channel)
#     num_channels = len(img.getbands())
    
#     for c in range(num_channels):
#         if num_channels == 3:
#             start_index = c * 256
#             end_index = (c + 1) * 256
#             channel_h = h[start_index:end_index]
#             color = colors[c]
#         elif num_channels == 1:
#             channel_h = h
#             color = 'black'
#         else:
#             continue # Skip unsupported modes
        
#         # Draw the histogram bars
#         for i, count in enumerate(channel_h):
#             # Normalize count to histogram height
#             height = int(count * y_scale)
            
#             # Draw a line for the bar (1 pixel wide for high density)
#             x_start = int(PADDING + i * x_scale)
#             x_end = int(PADDING + (i + 1) * x_scale)
#             y1 = HISTO_HEIGHT - PADDING
#             y2 = y1 - height
            
#             # Use the center of the calculated width for the line
#             x_center = (x_start + x_end) / 2
            
#             draw.line((x_center, y1, x_center, y2), fill=color, width=1)
        
#         # If it's grayscale, we only iterate once
#         if num_channels == 1:
#             break
            
#     # Display the histogram image in the new window
#     # We need to keep a reference to tk_histo_img inside the function/window
#     tk_histo_img = ImageTk.PhotoImage(histo_img)
    
#     histo_canvas = tk.Canvas(histo_window, width=HISTO_WIDTH, height=HISTO_HEIGHT, bg='white', highlightthickness=0)
#     histo_canvas.pack(padx=10, pady=10)
#     histo_canvas.create_image(0, 0, image=tk_histo_img, anchor='nw')
#     histo_canvas.image = tk_histo_img # Keep reference

# # --- Cropping Functions ---
# def start_crop(event):
#     global cropping, start_x, start_y, crop_rectangle
#     if img:
#         # Map canvas coordinates to image coordinates
#         canvas_x = canvas_right.canvasx(event.x)
#         canvas_y = canvas_right.canvasy(event.y)
        
#         # Check if click is near the displayed image
#         image_id = canvas_right.find_withtag("current_image")
#         if not image_id:
#             return

#         image_coords = canvas_right.coords(image_id[0])
#         center_x, center_y = image_coords[0], image_coords[1]
        
#         # Get image dimensions from the PhotoImage object
#         tk_img_ref = canvas_right.image
#         if not tk_img_ref: return
        
#         disp_w = tk_img_ref.width()
#         disp_h = tk_img_ref.height()
        
#         img_start_x = center_x - disp_w // 2
#         img_start_y = center_y - disp_h // 2
#         img_end_x = center_x + disp_w // 2
#         img_end_y = center_y + disp_h // 2
        
#         if img_start_x <= canvas_x <= img_end_x and img_start_y <= canvas_y <= img_end_y:
#             cropping = True
#             start_x, start_y = canvas_x, canvas_y
            
#             # Delete previous rectangle if it exists
#             canvas_right.delete(crop_rectangle)
            
#             # Create a new rectangle (initial state)
#             crop_rectangle = canvas_right.create_rectangle(start_x, start_y, start_x, start_y, outline='#E74C3C', width=2, dash=(5, 2)) # Red outline for cropping
#         else:
#             cropping = False

# def draw_crop(event):
#     global crop_rectangle
#     if cropping and crop_rectangle:
#         canvas_x = canvas_right.canvasx(event.x)
#         canvas_y = canvas_right.canvasy(event.y)
        
#         # Constrain drawing within the bounds of the displayed image
#         image_id = canvas_right.find_withtag("current_image")
#         if not image_id: return
#         image_coords = canvas_right.coords(image_id[0])
#         center_x, center_y = image_coords[0], image_coords[1]
        
#         tk_img_ref = canvas_right.image
#         if not tk_img_ref: return
#         disp_w = tk_img_ref.width()
#         disp_h = tk_img_ref.height()
        
#         img_start_x = center_x - disp_w // 2
#         img_start_y = center_y - disp_h // 2
#         img_end_x = center_x + disp_w // 2
#         img_end_y = center_y + disp_h // 2
        
#         # Clamp x and y to image bounds
#         current_x = max(img_start_x, min(canvas_x, img_end_x))
#         current_y = max(img_start_y, min(canvas_y, img_end_y))
        
#         canvas_right.coords(crop_rectangle, start_x, start_y, current_x, current_y)

# def apply_crop(event):
#     global cropping, img, crop_rectangle
#     if cropping and crop_rectangle and img:
#         cropping = False
        
#         # Get final coordinates
#         x1, y1, x2, y2 = canvas_right.coords(crop_rectangle)
        
#         # Map canvas coordinates back to image coordinates
#         image_id = canvas_right.find_withtag("current_image")
#         if not image_id: return
        
#         image_coords = canvas_right.coords(image_id[0])
#         center_x, center_y = image_coords[0], image_coords[1]
        
#         tk_img_ref = canvas_right.image
#         if not tk_img_ref: return
#         disp_w = tk_img_ref.width()
#         disp_h = tk_img_ref.height()
        
#         img_start_x = center_x - disp_w // 2
#         img_start_y = center_y - disp_h // 2
        
#         # Calculate scaling factor
#         scale_x = img.size[0] / disp_w
#         scale_y = img.size[1] / disp_h
        
#         # Calculate crop box relative to original image size
#         # x_img = (x_canvas - img_start_x) * scale
        
#         original_x1 = int((min(x1, x2) - img_start_x) * scale_x)
#         original_y1 = int((min(y1, y2) - img_start_y) * scale_y)
#         original_x2 = int((max(x1, x2) - img_start_x) * scale_x)
#         original_y2 = int((max(y1, y2) - img_start_y) * scale_y)

#         # Ensure valid crop box and push history
#         if original_x2 > original_x1 and original_y2 > original_y1:
#             push_history()
#             img = img.crop((original_x1, original_y1, original_x2, original_y2))
#             update_canvas()
#         else:
#             messagebox.showwarning("Crop Error", "Invalid crop area selected.")
        
#         # Clean up the rectangle
#         canvas_right.delete(crop_rectangle)
#         crop_rectangle = None

# # --- UI Setup ---

# # Define a modern color palette
# COLOR_DARK_PANEL = '#2C3E50'    # Dark Charcoal Blue/Gray
# COLOR_ACCENT = '#3498DB'       # Professional Blue
# COLOR_ACCENT_HOVER = '#2980B9' # Darker Blue for hover
# COLOR_LIGHT_PANEL = '#ECF0F1'  # Very Light Gray
# COLOR_TEXT = 'white'
# FONT_MAIN = 'Inter'

# # Create the main window
# root = tk.Tk()
# root.title("Digital Image Processing Application")
# root.geometry("1200x700")
# root.configure(bg=COLOR_LIGHT_PANEL)

# # --- Styles (for ttk widgets) ---
# style = ttk.Style()
# # Use a modern, flat theme
# style.theme_use('clam') 

# # Configure the TButton style for a modern flat look
# style.configure("TButton", 
#                 font=(FONT_MAIN, 11, 'bold'), 
#                 padding=12, 
#                 relief="flat",
#                 background=COLOR_ACCENT, 
#                 foreground=COLOR_TEXT,
#                 borderwidth=0) 

# # Map the colors for interaction states
# style.map("TButton", 
#           background=[('active', COLOR_ACCENT_HOVER), 
#                       ('disabled', COLOR_LIGHT_PANEL)],
#           foreground=[('active', COLOR_TEXT)])

# # Configure Scrollbar style
# style.configure("Vertical.TScrollbar", 
#                 gripcount=0, 
#                 relief="flat", 
#                 background=COLOR_DARK_PANEL, 
#                 darkcolor=COLOR_DARK_PANEL, 
#                 lightcolor=COLOR_DARK_PANEL, 
#                 troughcolor=COLOR_DARK_PANEL, 
#                 bordercolor=COLOR_DARK_PANEL, 
#                 arrowcolor=COLOR_TEXT)

# # --- Main Layout Frames ---

# # Left Control Panel (Canvas for scrollability)
# canvas_left = tk.Canvas(root, bg=COLOR_DARK_PANEL, width=280, highlightthickness=0)
# canvas_left.pack(side='left', fill='y', padx=0, pady=0)

# # Scrollbar for left panel
# scrollbar_left = ttk.Scrollbar(root, orient='vertical', command=canvas_left.yview, style="Vertical.TScrollbar")
# scrollbar_left.pack(side='left', fill='y')
# canvas_left.configure(yscrollcommand=scrollbar_left.set)

# # Frame inside the canvas to hold the actual widgets
# frame_left = tk.Frame(canvas_left, bg=COLOR_DARK_PANEL, padx=15, pady=15)
# canvas_left.create_window((0, 0), window=frame_left, anchor='nw')

# # Bind the frame size change to update the scroll region
# frame_left.bind('<Configure>', lambda e: canvas_left.configure(scrollregion=canvas_left.bbox("all")))
# canvas_left.bind('<Configure>', lambda e: canvas_left.itemconfigure(canvas_left.winfo_children()[0], width=e.width))


# # Right Image Display Panel
# frame_right = tk.Frame(root, bg=COLOR_LIGHT_PANEL)
# frame_right.pack(side='right', fill='both', expand=True)

# # Original and Modified Image Frames
# frame_modified = tk.Frame(frame_right, bg=COLOR_LIGHT_PANEL)
# frame_modified.pack(fill='both', expand=True)

# # Title Label (Enhanced)
# title_label = tk.Label(frame_left, text="Digital Image Editor", font=(FONT_MAIN, 16, 'bold'), 
#                        background=COLOR_DARK_PANEL, foreground=COLOR_TEXT)
# title_label.pack(pady=(15, 25), padx=10, fill='x')

# # --- Control Widgets in frame_left ---

# # Upload Button
# upload_btn = ttk.Button(frame_left, text="Upload Image", command=upload_image)
# upload_btn.pack(pady=(15, 5), padx=15, fill='x')

# # Undo Button
# undo_btn = ttk.Button(frame_left, text="Undo Last Action", command=undo_last_action)
# undo_btn.pack(pady=5, padx=15, fill='x')

# # Grayscale Button
# grayscale_btn = ttk.Button(frame_left, text="Convert to Grayscale", command=convert_grayscale)
# grayscale_btn.pack(pady=(20, 5), padx=15, fill='x')

# # Rotate Button
# rotate_btn = ttk.Button(frame_left, text="Rotate 90° Clockwise", command=rotate_image)
# rotate_btn.pack(pady=5, padx=15, fill='x')

# # Invert Button
# invert_btn = ttk.Button(frame_left, text="Invert Colors", command=invert_image)
# invert_btn.pack(pady=5, padx=15, fill='x')

# # Histogram Button (NEW)
# histogram_btn = ttk.Button(frame_left, text="View Histogram", command=view_histogram)
# histogram_btn.pack(pady=5, padx=15, fill='x')

# # --- Flip Controls (Using tk.LabelFrame and tk.Radiobutton for color support) ---
# # Create a separation line
# separator = ttk.Separator(frame_left, orient='horizontal')
# separator.pack(fill='x', padx=15, pady=15)

# flip_frame = tk.LabelFrame(frame_left, text="Flip Direction", relief=tk.FLAT, borderwidth=0, 
#                            background=COLOR_DARK_PANEL, foreground=COLOR_TEXT, 
#                            font=(FONT_MAIN, 10))
# flip_frame.pack(pady=5, padx=15, fill='x')

# # Flip radio buttons
# flip_var = tk.StringVar(value="Horizontal")

# # Using tk.Radiobutton allows setting background/foreground colors
# flip_horizontal_rb = tk.Radiobutton(flip_frame, text="Horizontal", variable=flip_var, value="Horizontal", 
#                                     background=COLOR_DARK_PANEL, foreground=COLOR_TEXT, selectcolor=COLOR_DARK_PANEL)
# flip_horizontal_rb.pack(side='left', padx=10, pady=5)

# flip_vertical_rb = tk.Radiobutton(flip_frame, text="Vertical", variable=flip_var, value="Vertical", 
#                                   background=COLOR_DARK_PANEL, foreground=COLOR_TEXT, selectcolor=COLOR_DARK_PANEL)
# flip_vertical_rb.pack(side='left', padx=10, pady=5)

# flip_btn = ttk.Button(frame_left, text="Apply Flip", command=flip_image)
# flip_btn.pack(pady=(5, 20), padx=15, fill='x')

# # Reset Button (Styled separately as a cautionary action if desired, but keeping default for consistency)
# reset_btn = ttk.Button(frame_left, text="Reset Image to Original", command=reset_image)
# reset_btn.pack(pady=5, padx=15, fill='x')

# # Advanced Options Button
# advanced_btn = ttk.Button(frame_left, text="Advanced Options (External)", command=open_advanced_options)
# advanced_btn.pack(pady=5, padx=15, fill='x')

# # Image Properties Button
# properties_btn = ttk.Button(frame_left, text="View Image Properties", command=view_image_properties)
# properties_btn.pack(pady=5, padx=15, fill='x')

# # Crop tool instructions (Enhanced Label)
# crop_instruction = tk.Label(frame_left, text="\nCROP TOOL:\nClick and drag on the image to select area.\nRelease mouse to apply crop.", 
#                             background=COLOR_DARK_PANEL, foreground='#B3B6B7', # Lighter text for instructions
#                             font=(FONT_MAIN, 9), justify=tk.CENTER)
# crop_instruction.pack(pady=(30, 10), padx=15, fill='x')

# # --- Image Display Canvas ---

# # Canvas for the modified image display
# canvas_right = tk.Canvas(frame_modified, bg='white', highlightthickness=1, highlightbackground='#BDC3C7') # Subtle border
# canvas_right.pack(fill='both', expand=True, padx=20, pady=20) # Increased padding around canvas

# # Bind cropping functionality to the canvas
# canvas_right.bind("<ButtonPress-1>", start_crop)
# canvas_right.bind("<B1-Motion>", draw_crop)
# canvas_right.bind("<ButtonRelease-1>", apply_crop)

# # Bind resizing to update canvas (important for responsive image display)
# canvas_right.bind('<Configure>', lambda e: update_canvas())

# # Global image reference to prevent garbage collection
# tk_img = None

# # Start the main loop
# root.mainloop()
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk, ImageOps, ImageDraw
import os
import numpy as np
import subprocess
import sys
from pathlib import Path


# --- PySide6 Fallback for File Picking (Optional) ---

def pick_file_with_pyside():
    """Return a selected file path using PySide6's QFileDialog, or None if PySide6 isn't available or canceled.
    This creates a short-lived QApplication if needed and returns the chosen path string.
    """
    try:
        from PySide6.QtWidgets import QApplication, QFileDialog
    except Exception:
        return None

    app = QApplication.instance()
    created_app = False
    if app is None:
        app = QApplication([])
        created_app = True

    try:
        # Use native dialog where possible; filter for common image types.
        dialog_filter = "Images (*.png *.jpg *.jpeg);;All Files (*)"
        file_path, _ = QFileDialog.getOpenFileName(None, "Open Image", "", dialog_filter)
    except Exception:
        file_path = None

    # If we created a temporary QApplication, clean it up.
    if created_app:
        try:
            app.quit()
        except Exception:
            pass

    return file_path


# Global variables
img = None
original_img = None  # To store the original image
img_history = []  # To store the image history for undo functionality

# Cropping state
cropping = False
crop_rectangle = None  # To hold the cropping rectangle
start_x, start_y = 0, 0  # Starting coordinates for cropping/resizing

# Drag-Resize state
resizing = False
resize_mode = None # 'n', 's', 'e', 'w', 'ne', 'nw', 'se', 'sw'
resize_handles = {} # Dictionary to store handle IDs
resize_handle_size = 10
img_display_box = None # (x1, y1, x2, y2) of the currently displayed image on canvas
original_img_size_on_canvas = None # Size of the image when resizing started (disp_w, disp_h)
original_canvas_mouse_pos = None # Mouse position when resizing started (x, y)
current_temp_img = None # Temporary PIL image during drag


# Function to run other scripts
def _run_script(script_name):
    script_path = Path(__file__).parent / script_name
    if not script_path.exists():
        messagebox.showerror('Error', f"Script not found: {script_path}")
        return
    try:
        # Launch in a new process so the main window stays responsive
        subprocess.Popen([sys.executable, str(script_path)])
    except Exception as e:
        messagebox.showerror('Error', f'Failed to launch {script_name}: {e}')


# Function to open Advanced Options window
def open_advanced_options():
    _run_script('advanced_options.py')


# --- Resizing Helpers ---

def _get_cursor(mode):
    """Maps the resize mode (e.g., 'se') to a Tkinter cursor name."""
    cursor_map = {
        'nw': 'top_left_corner', 'n': 'top_side', 'ne': 'top_right_corner',
        'w': 'left_side', 'e': 'right_side',
        'sw': 'bottom_left_corner', 's': 'bottom_side', 'se': 'bottom_right_corner',
    }
    return cursor_map.get(mode, "")

def draw_resize_handles():
    """Draws 8 small interactive handles around the displayed image."""
    global resize_handles, img_display_box, resize_handle_size
    if not img_display_box or not img:
        return
        
    # x_min, y_min, x_max, y_max of the displayed image
    x1, y1, x2, y2 = img_display_box
    s = resize_handle_size // 2

    handle_positions = {
        'nw': (x1 - s, y1 - s), 'n': ((x1 + x2) / 2 - s, y1 - s), 'ne': (x2 - s, y1 - s),
        'w': (x1 - s, (y1 + y2) / 2 - s),                          'e': (x2 - s, (y1 + y2) / 2 - s),
        'sw': (x1 - s, y2 - s), 's': ((x1 + x2) / 2 - s, y2 - s), 'se': (x2 - s, y2 - s),
    }

    canvas_right.delete("resize_handles")
    resize_handles = {}
    
    for mode, (hx, hy) in handle_positions.items():
        # Create an oval for the handle
        handle_id = canvas_right.create_oval(
            hx, hy, hx + resize_handle_size, hy + resize_handle_size,
            fill='#3498DB', outline='white', width=2, tags=("resize_handles", mode)
        )
        resize_handles[mode] = handle_id
        
        # Change cursor on hover for better UX
        canvas_right.tag_bind(handle_id, "<Enter>", lambda e, m=mode: canvas_right.config(cursor=_get_cursor(m)))
        canvas_right.tag_bind(handle_id, "<Leave>", lambda e: canvas_right.config(cursor=""))

def get_handle_at_event(event):
    """Checks if the mouse event is over a resize handle and returns its mode ('se', 'nw', etc.)."""
    ids = canvas_right.find_overlapping(event.x, event.y, event.x, event.y)
    for id in ids:
        tags = canvas_right.gettags(id)
        if "resize_handles" in tags:
            # The mode tag is the second tag
            return tags[1]
    return None

def start_drag_resize(event):
    """Initializes the resize state if a handle is clicked."""
    global resizing, resize_mode, original_img_size_on_canvas, original_canvas_mouse_pos
    
    resize_mode = get_handle_at_event(event)

    if resize_mode and img_display_box and img:
        resizing = True
        
        # Save initial state for delta calculation
        tk_img_ref = canvas_right.image
        original_img_size_on_canvas = (tk_img_ref.width(), tk_img_ref.height())
        original_canvas_mouse_pos = (event.x, event.y)
        
        # Hide handles and indicate resizing mode
        canvas_right.delete("resize_handles")
        canvas_right.itemconfig("current_image", outline="#3498DB", width=2, dash=(5, 2))
        
        return True # Resizing started
    return False # No resize handle hit

def drag_resize(event):
    """Calculates the new size and updates the canvas image during a drag."""
    global current_temp_img, tk_img_temp
    
    if not resizing or not img_display_box:
        return
    
    initial_w, initial_h = original_img_size_on_canvas
    dx = event.x - original_canvas_mouse_pos[0]
    dy = event.y - original_canvas_mouse_pos[1]
    
    new_w = initial_w
    new_h = initial_h
    
    # Calculate new width/height based on drag direction
    if 'e' in resize_mode: new_w += dx
    if 'w' in resize_mode: new_w -= dx
    if 's' in resize_mode: new_h += dy
    if 'n' in resize_mode: new_h -= dy
        
    # Prevent negative/zero size
    new_w = max(10, new_w)
    new_h = max(10, new_h)

    # Scale back to original image size (to preserve aspect ratio of displayed temp image)
    ratio_x = img.size[0] / initial_w
    ratio_y = img.size[1] / initial_h

    target_img_w = int(new_w * ratio_x)
    target_img_h = int(new_h * ratio_y)
    
    # Create and display temporary image (fastest resampling for preview)
    try:
        current_temp_img = img.resize((target_img_w, target_img_h), Image.Resampling.NEAREST)
        temp_disp_img = current_temp_img.resize((new_w, new_h), Image.Resampling.NEAREST)

        # Update Tkinter photo image for current display
        tk_img_temp = ImageTk.PhotoImage(temp_disp_img)
        
        # Update the position of the displayed image
        image_id = canvas_right.find_withtag("current_image")
        if image_id:
            canvas_right.itemconfig(image_id[0], image=tk_img_temp)
            canvas_right.image = tk_img_temp
            
    except Exception:
        pass


def end_drag_resize(event):
    """Applies the final resize, pushes to history, and cleans up state."""
    global resizing, resize_mode, current_temp_img, img
    if resizing:
        resizing = False
        
        # Clean up outline
        canvas_right.itemconfig("current_image", outline="", dash="")
        
        if current_temp_img:
            # Apply the final resize to the actual image object
            push_history()
            img = current_temp_img.copy()
            current_temp_img = None
            
            # Update the canvas with the correctly resized image and redraw handles
            update_canvas()
        
        return True # Resizing finished
    return False # Resizing was not active


# --- Cropping Functions ---

def start_crop(event):
    global cropping, start_x, start_y, crop_rectangle
    if img:
        # Map canvas coordinates to image coordinates
        canvas_x = canvas_right.canvasx(event.x)
        canvas_y = canvas_right.canvasy(event.y)
        
        # Check if click is near the displayed image
        image_id = canvas_right.find_withtag("current_image")
        if not image_id:
            return False

        image_coords = canvas_right.coords(image_id[0])
        center_x, center_y = image_coords[0], image_coords[1]
        
        # Get image dimensions from the PhotoImage object
        tk_img_ref = canvas_right.image
        if not tk_img_ref: return False
        
        disp_w = tk_img_ref.width()
        disp_h = tk_img_ref.height()
        
        img_start_x = center_x - disp_w // 2
        img_start_y = center_y - disp_h // 2
        img_end_x = center_x + disp_w // 2
        img_end_y = center_y + disp_h // 2
        
        if img_start_x <= canvas_x <= img_end_x and img_start_y <= canvas_y <= img_end_y:
            # Check if the click is not on a resize handle
            if not get_handle_at_event(event):
                cropping = True
                start_x, start_y = canvas_x, canvas_y
                
                # Delete previous rectangle if it exists
                canvas_right.delete("crop_rect")
                
                # Create a new rectangle (initial state)
                crop_rectangle = canvas_right.create_rectangle(start_x, start_y, start_x, start_y, 
                                                               outline='#E74C3C', width=2, dash=(5, 2), tags="crop_rect") # Red outline for cropping
                return True
        cropping = False
        return False

def draw_crop(event):
    global crop_rectangle
    if cropping and crop_rectangle:
        canvas_x = canvas_right.canvasx(event.x)
        canvas_y = canvas_right.canvasy(event.y)
        
        # Constrain drawing within the bounds of the displayed image
        if not img_display_box: return
        img_start_x, img_start_y, img_end_x, img_end_y = img_display_box
        
        # Clamp x and y to image bounds
        current_x = max(img_start_x, min(canvas_x, img_end_x))
        current_y = max(img_start_y, min(canvas_y, img_end_y))
        
        canvas_right.coords(crop_rectangle, start_x, start_y, current_x, current_y)

def apply_crop(event):
    global cropping, img, crop_rectangle
    if cropping and crop_rectangle and img:
        cropping = False
        
        # Get final coordinates
        x1, y1, x2, y2 = canvas_right.coords(crop_rectangle)
        
        # Map canvas coordinates back to image coordinates
        if not img_display_box: return
        img_start_x, img_start_y, _, _ = img_display_box

        tk_img_ref = canvas_right.image
        if not tk_img_ref: return
        disp_w = tk_img_ref.width()
        disp_h = tk_img_ref.height()
        
        # Calculate scaling factor
        scale_x = img.size[0] / disp_w
        scale_y = img.size[1] / disp_h
        
        # Calculate crop box relative to original image size
        original_x1 = int((min(x1, x2) - img_start_x) * scale_x)
        original_y1 = int((min(y1, y2) - img_start_y) * scale_y)
        original_x2 = int((max(x1, x2) - img_start_x) * scale_x)
        original_y2 = int((max(y1, y2) - img_start_y) * scale_y)

        # Ensure valid crop box and push history
        if original_x2 > original_x1 and original_y2 > original_y1:
            push_history()
            img = img.crop((original_x1, original_y1, original_x2, original_y2))
            update_canvas()
        else:
            messagebox.showwarning("Crop Error", "Invalid crop area selected.")
        
        # Clean up the rectangle
        canvas_right.delete("crop_rect")
        crop_rectangle = None


# --- Unified Event Handlers ---

def handle_press(event):
    """Handles the start of a drag, checking for resize handle first, then crop area."""
    global resizing, cropping
    
    # 1. Try to start resizing
    if start_drag_resize(event):
        return
        
    # 2. If not resizing, try to start cropping
    if start_crop(event):
        return

def handle_drag(event):
    """Handles the drag motion for either resizing or cropping."""
    if resizing:
        drag_resize(event)
    elif cropping:
        draw_crop(event)

def handle_release(event):
    """Handles the end of a drag, applying resize or crop."""
    if resizing:
        end_drag_resize(event)
    elif cropping:
        apply_crop(event)


# Function to update the canvas content (displays the image and handles)
def update_canvas():
    global img, tk_img, canvas_right, img_display_box
    if img:
        # Prepare the image for display
        # Resize image to fit the canvas while maintaining aspect ratio
        canvas_width = canvas_right.winfo_width() - 40 # Subtract padding/margin
        canvas_height = canvas_right.winfo_height() - 40 # Subtract padding/margin
        
        if canvas_width <= 0 or canvas_height <= 0:
            # Handle case where window is not fully visible/sized yet
            return

        img_width, img_height = img.size
        
        # Calculate new dimensions
        ratio_w = canvas_width / img_width
        ratio_h = canvas_height / img_height
        ratio = min(ratio_w, ratio_h)
        
        new_width = int(img_width * ratio)
        new_height = int(img_height * ratio)

        # Ensure the image fits within the bounds and is not too small
        if new_width > 0 and new_height > 0:
            # Use LANCZOS for high quality resizing
            # Ensure we convert back to RGB if the image mode changed (e.g. to HSV) for standard display
            display_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # If the image mode is 'HSV', convert it back to 'RGB' for display
            if display_img.mode == 'HSV':
                display_img = display_img.convert('RGB')
                
            tk_img = ImageTk.PhotoImage(display_img)
            
            # Clear previous content on canvas
            canvas_right.delete("all")
            
            # Center the image on the canvas
            center_x = canvas_right.winfo_width() / 2
            center_y = canvas_right.winfo_height() / 2
            
            canvas_right.create_image(center_x, center_y, image=tk_img, anchor='center', tags="current_image")
            canvas_right.image = tk_img # Keep a reference

            # Store the coordinates of the displayed image bounds (for resize/crop calculations)
            img_display_box = (
                center_x - new_width // 2,
                center_y - new_height // 2,
                center_x + new_width // 2,
                center_y + new_height // 2
            )
            
            draw_resize_handles()


# Function to upload an image
def upload_image():
    global img, original_img, img_history
    
    file_path = pick_file_with_pyside()
    if file_path is None:
        # Fallback to tkinter dialog if PySide6 failed or is not installed
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.gif")])

    if file_path:
        try:
            # Ensure image is loaded in a usable format (RGB is generally safe)
            new_img = Image.open(file_path).convert("RGB")
            original_img = new_img.copy()
            img = new_img.copy()
            img_history = [img.copy()]  # Start history with the uploaded image
            update_canvas()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image: {e}")

# Function to push current image state to history
def push_history():
    global img, img_history
    if img:
        img_history.append(img.copy())
        # Keep history size reasonable (e.g., last 10 steps)
        if len(img_history) > 10:
            img_history.pop(0)

# Function for undo operation
def undo_last_action():
    global img, img_history
    if len(img_history) > 1:
        # Remove current state and revert to the previous one
        img_history.pop()
        img = img_history[-1].copy()
        update_canvas()
    elif len(img_history) == 1:
        messagebox.showinfo("Info", "This is the original image. Cannot undo further.")
    else:
        messagebox.showwarning("Warning", "No image actions to undo.")

# Function to apply Grayscale
def convert_grayscale():
    global img
    if img:
        push_history()
        img = ImageOps.grayscale(img)
        update_canvas()
    else:
        messagebox.showwarning("Warning", "No image loaded")

# Function to rotate the image
def rotate_image():
    global img
    if img:
        push_history()
        img = img.rotate(90, expand=True) # Rotate 90 degrees clockwise
        update_canvas()
    else:
        messagebox.showwarning("Warning", "No image loaded")

# Function to flip the image
def flip_image():
    global img
    flip_direction = flip_var.get()
    if img:
        push_history()
        if flip_direction == "Horizontal":
            img = ImageOps.mirror(img) # Flip horizontally
        elif flip_direction == "Vertical":
            img = ImageOps.flip(img) # Flip vertically
        update_canvas()
    else:
        messagebox.showwarning("Warning", "No image loaded")

# Function to invert the image colors
def invert_image():
    global img
    if img:
        push_history()
        # Invert colors using ImageOps
        img = ImageOps.invert(img)
        update_canvas()
    else:
        messagebox.showwarning("Warning", "No image loaded")

# Function to convert RGB to HSV (Uses PIL's built-in conversion)
def convert_hsv():
    global img
    if img:
        push_history()
        try:
            # PIL's convert method handles the RGB to HSV conversion efficiently
            # The resulting image mode will be 'HSV'
            img = img.convert("HSV")
            update_canvas()
            messagebox.showinfo("Success", "Image converted to HSV mode. Colors may appear unusual until the image is converted back to RGB or Grayscale.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to convert to HSV: {e}")
            if len(img_history) > 1:
                img_history.pop() # Remove history entry if conversion failed
    else:
        messagebox.showwarning("Warning", "No image loaded")

# Function to convert to Binary (Thresholding)
def convert_binary():
    global img
    if img:
        push_history()
        try:
            # 1. Convert to Grayscale (Mode 'L') for thresholding
            grayscale_img = img.convert("L")
            
            # 2. Apply a fixed threshold (128 is the midpoint)
            threshold = 128 
            # Use Image.point to map pixel values: if > 128 -> 255 (white), else 0 (black)
            binary_img = grayscale_img.point(lambda p: 255 if p > threshold else 0)
            
            # 3. Convert back to RGB for consistent display and further processing
            img = binary_img.convert("RGB")
            update_canvas()
            messagebox.showinfo("Success", f"Image converted to Binary using threshold: {threshold}")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to perform binary conversion: {e}")
            if len(img_history) > 1:
                img_history.pop()

    else:
        messagebox.showwarning("Warning", "No image loaded")


# Function to reset the image to the original
def reset_image():
    global img, original_img, img_history
    if original_img:
        img = original_img.copy()
        img_history = [img.copy()] # Reset history
        update_canvas()
    else:
        messagebox.showwarning("Warning", "No original image saved to reset to.")

# Function to view image properties
def view_image_properties():
    if img:
        properties = f"""
Format: {img.format}
Mode: {img.mode}
Size (W x H): {img.size[0]} x {img.size[1]} pixels
Pixel Count: {img.size[0] * img.size[1]}
"""
        messagebox.showinfo("Image Properties", properties)
    else:
        messagebox.showwarning("Warning", "No image loaded")

# --- Histogram Function ---
def view_histogram():
    global img
    if not img:
        messagebox.showwarning("Warning", "No image loaded to display histogram.")
        return

    # Create a new Toplevel window for the histogram
    histo_window = tk.Toplevel(root)
    histo_window.title("Image Histogram")
    
    try:
        # Check image mode and calculate histogram
        # Convert to RGB temporarily for consistent histogram calculation if needed
        temp_img = img.convert('RGB') if img.mode != 'RGB' else img
        h = temp_img.histogram()
    except ValueError:
        messagebox.showerror("Error", "Could not calculate histogram for the current image format.")
        return

    # Histogram plotting parameters
    HISTO_WIDTH = 512
    HISTO_HEIGHT = 200
    PADDING = 5
    
    # Determine the maximum count across all channels for normalization
    try:
        max_count = max(h)
    except ValueError: # Handle empty histogram list
        max_count = 1 
    
    # Create the blank histogram plot image
    histo_img = Image.new('RGB', (HISTO_WIDTH, HISTO_HEIGHT), color='white')
    draw = ImageDraw.Draw(histo_img)
    
    # Colors for RGB channels
    colors = ['red', 'green', 'blue']
    
    # Draw axes
    draw.line((PADDING, HISTO_HEIGHT - PADDING, HISTO_WIDTH - PADDING, HISTO_HEIGHT - PADDING), fill='gray', width=1) # X-axis
    draw.line((PADDING, PADDING, PADDING, HISTO_HEIGHT - PADDING), fill='gray', width=1) # Y-axis
    
    # Scale factors
    x_scale = (HISTO_WIDTH - 2 * PADDING) / 256
    y_scale = (HISTO_HEIGHT - 2 * PADDING) / max_count
    
    # Check if image is RGB (3 channels) or Grayscale (1 channel)
    num_channels = len(temp_img.getbands())
    
    for c in range(num_channels):
        if num_channels == 3:
            start_index = c * 256
            end_index = (c + 1) * 256
            channel_h = h[start_index:end_index]
            color = colors[c]
        elif num_channels == 1:
            channel_h = h
            color = 'black'
        else:
            continue # Skip unsupported modes
        
        # Draw the histogram bars
        for i, count in enumerate(channel_h):
            # Normalize count to histogram height
            height = int(count * y_scale)
            
            # Draw a line for the bar (1 pixel wide for high density)
            x_start = int(PADDING + i * x_scale)
            x_center = x_start + 0.5 # Center the 1-pixel line
            y1 = HISTO_HEIGHT - PADDING
            y2 = y1 - height
            
            draw.line((x_center, y1, x_center, y2), fill=color, width=1)
        
        # If it's grayscale, we only iterate once
        if num_channels == 1:
            break
            
    # Display the histogram image in the new window
    tk_histo_img = ImageTk.PhotoImage(histo_img)
    
    histo_canvas = tk.Canvas(histo_window, width=HISTO_WIDTH, height=HISTO_HEIGHT, bg='white', highlightthickness=0)
    histo_canvas.pack(padx=10, pady=10)
    histo_canvas.create_image(0, 0, image=tk_histo_img, anchor='nw')
    histo_canvas.image = tk_histo_img # Keep reference


# --- UI Setup ---

# Define a modern color palette
COLOR_DARK_PANEL = '#2C3E50'    
COLOR_ACCENT = '#3498DB'        
COLOR_ACCENT_HOVER = '#2980B9' 
COLOR_LIGHT_PANEL = '#ECF0F1'  
COLOR_TEXT = 'white'
FONT_MAIN = 'Inter'

# Create the main window
root = tk.Tk()
root.title("Digital Image Processing Application")
root.geometry("1200x700")
root.configure(bg=COLOR_LIGHT_PANEL)

# --- Styles (for ttk widgets) ---
style = ttk.Style()
style.theme_use('clam') 

style.configure("TButton", 
                font=(FONT_MAIN, 11, 'bold'), 
                padding=12, 
                relief="flat",
                background=COLOR_ACCENT, 
                foreground=COLOR_TEXT,
                borderwidth=0) 

style.map("TButton", 
          background=[('active', COLOR_ACCENT_HOVER), 
                      ('disabled', COLOR_LIGHT_PANEL)],
          foreground=[('active', COLOR_TEXT)])

style.configure("Vertical.TScrollbar", 
                gripcount=0, 
                relief="flat", 
                background=COLOR_DARK_PANEL, 
                darkcolor=COLOR_DARK_PANEL, 
                lightcolor=COLOR_DARK_PANEL, 
                troughcolor=COLOR_DARK_PANEL, 
                bordercolor=COLOR_DARK_PANEL, 
                arrowcolor=COLOR_TEXT)

# --- Main Layout Frames ---

# Left Control Panel (Canvas for scrollability)
canvas_left = tk.Canvas(root, bg=COLOR_DARK_PANEL, width=280, highlightthickness=0)
canvas_left.pack(side='left', fill='y', padx=0, pady=0)

# Scrollbar for left panel
scrollbar_left = ttk.Scrollbar(root, orient='vertical', command=canvas_left.yview, style="Vertical.TScrollbar")
scrollbar_left.pack(side='left', fill='y')
canvas_left.configure(yscrollcommand=scrollbar_left.set)

# Frame inside the canvas to hold the actual widgets
frame_left = tk.Frame(canvas_left, bg=COLOR_DARK_PANEL, padx=15, pady=15)
canvas_left.create_window((0, 0), window=frame_left, anchor='nw')

frame_left.bind('<Configure>', lambda e: canvas_left.configure(scrollregion=canvas_left.bbox("all")))
canvas_left.bind('<Configure>', lambda e: canvas_left.itemconfigure(canvas_left.winfo_children()[0], width=e.width))


# Right Image Display Panel
frame_right = tk.Frame(root, bg=COLOR_LIGHT_PANEL)
frame_right.pack(side='right', fill='both', expand=True)

# Original and Modified Image Frames
frame_modified = tk.Frame(frame_right, bg=COLOR_LIGHT_PANEL)
frame_modified.pack(fill='both', expand=True)

# Title Label (Enhanced)
title_label = tk.Label(frame_left, text="Digital Image Editor", font=(FONT_MAIN, 16, 'bold'), 
                       background=COLOR_DARK_PANEL, foreground=COLOR_TEXT)
title_label.pack(pady=(15, 25), padx=10, fill='x')

# --- Control Widgets in frame_left ---

# Upload Button
upload_btn = ttk.Button(frame_left, text="Upload Image", command=upload_image)
upload_btn.pack(pady=(15, 5), padx=15, fill='x')

# Undo Button
undo_btn = ttk.Button(frame_left, text="Undo Last Action", command=undo_last_action)
undo_btn.pack(pady=5, padx=15, fill='x')

# --- Conversions & Filters ---

grayscale_btn = ttk.Button(frame_left, text="Convert to Grayscale", command=convert_grayscale)
grayscale_btn.pack(pady=(20, 5), padx=15, fill='x')

invert_btn = ttk.Button(frame_left, text="Invert Colors", command=invert_image)
invert_btn.pack(pady=5, padx=15, fill='x')

hsv_btn = ttk.Button(frame_left, text="Convert to HSV", command=convert_hsv)
hsv_btn.pack(pady=5, padx=15, fill='x')

binary_btn = ttk.Button(frame_left, text="Convert to Binary (T=128)", command=convert_binary)
binary_btn.pack(pady=5, padx=15, fill='x')

# Histogram Button
histogram_btn = ttk.Button(frame_left, text="View Histogram", command=view_histogram)
histogram_btn.pack(pady=5, padx=15, fill='x')

# --- Geometric Operations ---

rotate_btn = ttk.Button(frame_left, text="Rotate 90° Clockwise", command=rotate_image)
rotate_btn.pack(pady=(20, 5), padx=15, fill='x')


# Flip Controls
separator = ttk.Separator(frame_left, orient='horizontal')
separator.pack(fill='x', padx=15, pady=15)

flip_frame = tk.LabelFrame(frame_left, text="Flip Direction", relief=tk.FLAT, borderwidth=0, 
                           background=COLOR_DARK_PANEL, foreground=COLOR_TEXT, 
                           font=(FONT_MAIN, 10))
flip_frame.pack(pady=5, padx=15, fill='x')

# Flip radio buttons
flip_var = tk.StringVar(value="Horizontal")

flip_horizontal_rb = tk.Radiobutton(flip_frame, text="Horizontal", variable=flip_var, value="Horizontal", 
                                     background=COLOR_DARK_PANEL, foreground=COLOR_TEXT, selectcolor=COLOR_DARK_PANEL)
flip_horizontal_rb.pack(side='left', padx=10, pady=5)

flip_vertical_rb = tk.Radiobutton(flip_frame, text="Vertical", variable=flip_var, value="Vertical", 
                                  background=COLOR_DARK_PANEL, foreground=COLOR_TEXT, selectcolor=COLOR_DARK_PANEL)
flip_vertical_rb.pack(side='left', padx=10, pady=5)

flip_btn = ttk.Button(frame_left, text="Apply Flip", command=flip_image)
flip_btn.pack(pady=(5, 20), padx=15, fill='x')

# --- Utility Buttons ---

reset_btn = ttk.Button(frame_left, text="Reset Image to Original", command=reset_image)
reset_btn.pack(pady=5, padx=15, fill='x')

properties_btn = ttk.Button(frame_left, text="View Image Properties", command=view_image_properties)
properties_btn.pack(pady=5, padx=15, fill='x')

advanced_btn = ttk.Button(frame_left, text="Advanced Options (External)", command=open_advanced_options)
advanced_btn.pack(pady=5, padx=15, fill='x')


# Crop/Resize tool instructions
crop_instruction = tk.Label(frame_left, text="\nINTERACTION TOOLS:\nDrag corner handles to RESIZE.\nClick and drag on the image body to CROP.", 
                            background=COLOR_DARK_PANEL, foreground='#B3B6B7', 
                            font=(FONT_MAIN, 9), justify=tk.CENTER)
crop_instruction.pack(pady=(30, 10), padx=15, fill='x')

# --- Image Display Canvas ---

# Canvas for the modified image display
canvas_right = tk.Canvas(frame_modified, bg='white', highlightthickness=1, highlightbackground='#BDC3C7') 
canvas_right.pack(fill='both', expand=True, padx=20, pady=20) 

# Bind cropping and resizing functionality to the canvas (unified handlers)
canvas_right.bind("<ButtonPress-1>", handle_press)
canvas_right.bind("<B1-Motion>", handle_drag)
canvas_right.bind("<ButtonRelease-1>", handle_release)

# Bind resizing to update canvas (important for responsive image display)
canvas_right.bind('<Configure>', lambda e: update_canvas())

# Global image reference to prevent garbage collection
tk_img = None
tk_img_temp = None 

# Start the main loop
root.mainloop()