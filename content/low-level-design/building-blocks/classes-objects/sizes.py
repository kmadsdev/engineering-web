# Step 4 of the build once more, with the Python that runs this file.
import runpy, sys
sys.path.insert(0, "build")
runpy.run_path("build/step4.py", run_name="__main__")
