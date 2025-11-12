# import tkinter as tk
# from tkinter import ttk
# import subprocess
# import sys
# from pathlib import Path


# # Helper to run another script using the same Python interpreter
# def _run_script(script_name):
#     script_path = Path(__file__).parent / script_name
#     if not script_path.exists():
#         tk.messagebox.showerror('Error', f"Script not found: {script_path}")
#         return
#     try:
#         # Launch in a new process so the advanced window stays responsive
#         subprocess.Popen([sys.executable, str(script_path)])
#     except Exception as e:
#         tk.messagebox.showerror('Error', f'Failed to launch {script_name}:\n{e}')


# # Function to open Tonal Transformations window
# def open_tonal_transformations():
#     _run_script('tonal_trans.py')


# # Function to open Color Balancing window
# def open_color_balancing():
#     _run_script('color_balancing.py')


# # Function to open Filters window
# def open_filters():
#     _run_script('filters.py')


# # Function to open Image Segmentation window
# def open_image_segmentation():
#     # Note: the image segmentation script in this repo is named 'Image_segmentation.py'
#     _run_script('Image_segmentation.py')


# # Create the advanced options window
# advanced_window = tk.Tk()
# advanced_window.title("Advanced Image Manipulation")
# advanced_window.geometry("600x500")

# # Advanced options content
# advanced_label = tk.Label(advanced_window, text="Advanced Image Manipulations", font=('Helvetica', 16, 'bold'))
# advanced_label.pack(pady=20)

# # Buttons to open tonal transformations and color balancing
# tonal_btn = ttk.Button(advanced_window, text="Tonal Transformations", command=open_tonal_transformations)
# tonal_btn.pack(pady=20)

# color_balancing_btn = ttk.Button(advanced_window, text="Color Balancing", command=open_color_balancing)
# color_balancing_btn.pack(pady=20)

# filters_btn = ttk.Button(advanced_window, text="Filters", command=open_filters)
# filters_btn.pack(pady=20)

# image_segmentation_btn = ttk.Button(advanced_window, text="Image Segmentation", command=open_image_segmentation)
# image_segmentation_btn.pack(pady=20)

# # Start the main loop
# advanced_window.mainloop()

# import tkinter as tk
# from tkinter import ttk, messagebox
# import subprocess
# import sys
# from pathlib import Path


# # Helper to run another script using the same Python interpreter
# def _run_script(script_name):
#     # Determine the directory of the current script (advanced_options.py)
#     # and construct the absolute path to the target script.
#     script_path = Path(__file__).resolve().parent / script_name
    
#     if not script_path.exists():
#         messagebox.showerror('Error', f"Script not found: {script_path}")
#         return
#     try:
#         # Launch in a new process so the advanced window stays responsive
#         subprocess.Popen([sys.executable, str(script_path)])
#     except Exception as e:
#         messagebox.showerror('Error', f'Failed to launch {script_name}: {e}')


# # Function to open Tonal Transformations window
# def open_tonal_transformations():
#     _run_script('tonal_trans.py')


# # Function to open Color Balancing window
# def open_color_balancing():
#     _run_script('color_balancing.py')


# # Function to open Filters window
# def open_filters():
#     _run_script('filters.py')


# # Function to open Image Segmentation window
# def open_image_segmentation():
#     # Note: the image segmentation script in this repo is named 'Image_segmentation.py'
#     _run_script('Image_segmentation.py')


# if __name__ == "__main__":
#     # Create the advanced options window
#     advanced_window = tk.Tk()
#     advanced_window.title("Advanced Image Manipulation")
#     advanced_window.geometry("600x500")

#     # Advanced options content
#     advanced_label = tk.Label(advanced_window, text="Advanced Image Manipulations", font=('Helvetica', 16, 'bold'))
#     advanced_label.pack(pady=20)

#     # Buttons to open tonal transformations and color balancing
#     tonal_btn = ttk.Button(advanced_window, text="Tonal Transformations", command=open_tonal_transformations)
#     tonal_btn.pack(pady=20)

#     color_balancing_btn = ttk.Button(advanced_window, text="Color Balancing", command=open_color_balancing)
#     color_balancing_btn.pack(pady=20)

#     filters_btn = ttk.Button(advanced_window, text="Filters", command=open_filters)
#     filters_btn.pack(pady=20)

#     image_segmentation_btn = ttk.Button(advanced_window, text="Image Segmentation", command=open_image_segmentation)
#     image_segmentation_btn.pack(pady=20)

#     advanced_window.mainloop()


import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import sys
from pathlib import Path

# --- Script Execution Helper ---

def _run_script(script_name):
    """
    Launches an external script (like tonal_trans.py) in a new process 
    using the current Python interpreter.
    Checks if the script file exists and provides an error if not found.
    """
    
    # Construct the full path relative to where advanced_options.py is located
    script_path = Path(__file__).parent / script_name
    
    if not script_path.exists():
        # Display a helpful error message showing the exact path it couldn't find
        messagebox.showerror('Error', 
                             f"Script not found!\n\n"
                             f"Attempted path: {script_path.resolve()}\n\n"
                             f"Please ensure '{script_name}' exists in the same directory.")
        return
        
    try:
        # Launch the script using the current Python interpreter
        # subprocess.Popen is used to open the script in a new, non-blocking window
        subprocess.Popen([sys.executable, str(script_path)])
    except Exception as e:
        messagebox.showerror('Error', f'Failed to launch {script_name}:\n{e}')


# --- Functions to open each option ---

def open_tonal_transformations():
    """Opens the Tonal Transformations tool."""
    _run_script('tonal_trans.py')

def open_color_balancing():
    """Opens the Color Balancing tool."""
    _run_script('color_balancing.py')

def open_filters():
    """Placeholder for Filters tool."""
    # Assuming the filter script is named filters.py
    _run_script('filters.py')

def open_image_segmentation():
    """Placeholder for Image Segmentation tool."""
    # Assuming the segmentation script is named Image_segmentation.py
    _run_script('Image_segmentation.py')


# --- UI Setup ---

advanced_window = tk.Tk()
advanced_window.title("Advanced Image Manipulation")
advanced_window.geometry("600x500")

# Advanced options content
advanced_label = tk.Label(advanced_window, text="Advanced Image Manipulations", font=('Helvetica', 16, 'bold'))
advanced_label.pack(pady=20)

# Buttons
tonal_btn = ttk.Button(advanced_window, text="Tonal Transformations (Brightness, Gamma, Log)", command=open_tonal_transformations)
tonal_btn.pack(pady=15, padx=20, fill='x')

color_balancing_btn = ttk.Button(advanced_window, text="Color Balancing (Saturation, RGB Gain)", command=open_color_balancing)
color_balancing_btn.pack(pady=15, padx=20, fill='x')

filters_btn = ttk.Button(advanced_window, text="Filters (Convolution/Masking)", command=open_filters)
filters_btn.pack(pady=15, padx=20, fill='x')

image_segmentation_btn = ttk.Button(advanced_window, text="Image Segmentation (Thresholding)", command=open_image_segmentation)
image_segmentation_btn.pack(pady=15, padx=20, fill='x')

advanced_window.mainloop()