"""This file acts as the main module for this script."""

import traceback
import adsk.core
import adsk.fusion
# import adsk.cam
# import adsk.drawing

# Initialize the global variables for the Application and UserInterface objects.
app = adsk.core.Application.get()
ui  = app.userInterface


def run(_context: str):
    """This function is called by Fusion when the script is run."""

    try:
        design = adsk.fusion.Design.cast(app.activeProduct)
        root = design.rootComponent
        selection = ui.selectEntity("Select a body", "SolidBodies")
        if not selection:
            return
        body = adsk.fusion.BRepBody.cast(selection.entity)

        properties = body.getPhysicalProperties(adsk.fusion.CalculationAccuracy.VeryHighCalculationAccuracy)
        com = properties.centerOfMass
        
        success, axis1, axis2, axis3 = properties.getPrincipalAxes()
        

        sketch = root.sketches.add(root.xYConstructionPlane)
        sketch.name = "Principal axes"
        Length = 40.0

        for axis in [axis1, axis2, axis3]:
            start_pt = adsk.core.Point3D.create(com.x - (axis.x * Length), com.y - (axis.y * Length), com.z - (axis.z * Length))
            end_pt = adsk.core.Point3D.create(com.x + (axis.x * Length), com.y + (axis.y * Length), com.z + (axis.z * Length))
            sketch.sketchCurves.sketchLines.addByTwoPoints(sketch.modelToSketchSpace(start_pt), sketch.modelToSketchSpace(end_pt))



        ui.messageBox("Axes Drawn !")
    except:  #pylint:disable=bare-except
        # Write the error message to the TEXT COMMANDS window.
        app.log(f'Failed:\n{traceback.format_exc()}')
        ui.messageBox(f'Failed:\n{traceback.format_exc()}')
