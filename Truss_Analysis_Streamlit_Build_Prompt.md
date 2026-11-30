# Build prompt — Interactive 2D Truss Analysis in Streamlit

## Role and objective

Act as a structural mechanics software engineer and Python developer. Build a complete, locally runnable Streamlit application that lets students and instructors draw a planar truss, apply joint loads and supports, solve for reactions and axial member forces using deterministic statics, inspect the worked equilibrium equations, and download a standalone HTML report with annotated diagrams.

Implement the application in Python. Use Streamlit, NumPy or SciPy, a Python plotting library, and pytest. Use existing Python-accessible visualization widgets and Python-generated HTML/SVG. No custom JavaScript/TypeScript application source, LLM, API keys, or backend service. Generated HTML and SVG are report formats. Deliver executable code and verify the actual workflow.

## 1. Model and assumptions

- Analyze planar, pin-jointed trusses with straight two-force members, ideal bilateral restraints, and static nodal loads. Use undeformed geometry and axial-only member forces. Describe these assumptions in the UI and report.
- Scope the first release to unique equilibrium solutions for stable, statically determinate trusses. Material properties and cross-sectional area are unnecessary for this force-only solver. Exclude deflection, member capacity, buckling, unilateral contact, moving loads, and distributed loads. Treat self-weight as external input only if represented explicitly by user-entered joint loads. Clearly label the app as educational force analysis.
- Use stable IDs for joints, members, supports, and loads. Store the project model separately from UI state. On edits, invalidate results for the old model and prevent export of stale results. Version and validate the project JSON schema. Support save/reopen through JSON upload and download.

## 2. Build the Streamlit editor

- Provide a scaled 2D drawing area with equal axis aspect ratio, origin, grid, pan/zoom, and selectable labeled nodes. Use explicit interaction modes for node placement or selection and connecting members. Provide grid or approximate placement with precise coordinate entry and editing. If the Python-accessible widget only returns existing point selections, render a selectable snap grid for placement and state that limitation. Always provide node and member tables and dropdown controls as a keyboard-accessible fallback. Verify that clicks and reruns cannot add duplicate entities.
- To add a member, select two existing nodes, preview the connection, and commit it. Support edits and deletions with a visible account of dependent members, loads, or supports affected by a node deletion. Crossing lines do not connect unless the user creates a node and splits the members. Flag overlaps and members passing through existing joints without connectivity.
- Ask for project title, a length unit and a force unit, joint IDs and coordinates, member endpoints, support location and type, and forces for each load case. Offer common SI and US customary choices such as m, mm, ft, in and N, kN, lbf, kip. Display units on inputs, axes, outputs, and reports. Normalize to one internal unit system, and make switching display units preserve the model's physical quantities. Use force × length for moments. Keep the displayed precision configurable and separate from numerical tolerances.
- Offer free joints, a pin with independent x/y reactions, and a roller with one prescribed reaction direction. Default the roller reaction to vertical, and allow an angle for inclined supports. Label the angle as the reaction direction measured counterclockwise from global +x. Mark the restraint direction visibly. Each case supports multiple joint point loads, entered as signed Fx/Fy or as magnitude and angle counterclockwise from +x. Sum loads at each joint for analysis and retain their source entries. Show case name and selected case on every result. Label +x right, +y up, and positive moment counterclockwise.
- Organize the flow into Build, Analyze, and Report. Include a preloaded triangular example and allow a blank start. Show diagnostics beside affected entities and preserve entered data across reruns. Distinguish valid, unsolved, stale, and unsupported models.

## 3. Solve and validate equilibrium

Implement the method of joints as the general solver. A simultaneous solution of all joint equations is part of the method of joints.

1. Validate finite numeric inputs, references, support directions, unique IDs, duplicate undirected edges, zero or near-zero member lengths, isolated joints, and disconnected geometry. Refuse ambiguous or unsupported topology with specific messages.
2. Assign positive member force to tension. For member i–j, compute the unit vector from i to j and enter it in joint i's x/y rows; enter the opposite vector at joint j. Add one column per independent restraint direction and form A q = −p using all applied nodal forces. Document the row and column mappings. Explain the count m + r versus 2j as a preliminary check.
3. Use rank-revealing diagnostics and inspect the condition number. Compare rank with both row and column counts to distinguish deficient equilibrium constraints or mechanisms from nonunique forces/redundancy, allowing both to coexist. For unsupported or ill-conditioned models, show the count, rank, and applicable diagnostic. For a rank-deficient system, distinguish inconsistent loads from a compatible system with deficient constraints or nonunique forces. Never publish a least-squares force vector as a unique solution.
4. Verify each joint's x/y residual and whole-truss sums of x-force, y-force, and moments about a named origin, including support reactions. Use dimensionally appropriate scales and tolerances and show the maximum joint residual and global residuals. Block solved status if verification fails.
5. Preserve full precision internally. Report signed values, magnitudes, tension/compression/zero labels, and per-support reaction components. When a roller component along its entered direction is negative, flag that interpretation for physical contact while retaining the ideal bilateral result.

## 4. Produce worked calculations from solver data

Generate an auditable, step-by-step worked solution with deterministic templates backed by the exact geometry, equation coefficients, intermediate values, and verified results. The user should be able to reproduce the calculation by hand from the report.

- Start with the whole-truss free-body diagram and equations ΣFx = 0, ΣFy = 0, and ΣM = 0 about a labeled point. If those equations uniquely determine all support reactions, show substitutions and the solve. Otherwise, explain that reactions follow from simultaneous joint equilibrium and use the global equations as checks.
- In the joints view, show a selected joint's free-body diagram, member direction cosines, external forces, known reactions, unknown assumed tension arrows, both scalar equations, numerical substitutions, solved signed values, and residuals. Where a joint can be solved from prior known values, show that actual order and locally independent equations. If no next joint can be solved locally, show the remaining coupled equations with labels and describe the numerical solution accurately. Never fabricate a joint order or treat two collinear unknowns as independently solvable.
- Add a method-of-sections view for targeted member forces. Let the user select the joints on one side of the cut and optionally the moment center. Derive the crossing members from the partition. Show the isolated free-body diagram, known loads and reactions on that side, tension arrows on cut members, and the actual three planar equilibrium equations with moment arms and substituted values. Solve for the cut forces when the equations are consistent and have full column rank for one to three unknowns; otherwise explain the degeneracy and suggest selecting a different cut.
- Use the same structured calculation records for the UI and HTML. Round only for presentation and explain visible rounding differences where applicable.

## 5. Present and export results

- Display an annotated solved truss with member IDs, signed forces and units, accessible line and text encodings for tension, compression, and zero, plus labeled load and reaction arrows and a legend. Keep geometry to scale. Show arrow scaling if arrows are schematic. Show separate views for global and selected joint/section free-body diagrams.
- Provide a Streamlit download for a standalone UTF-8 HTML report that opens offline without a server, CDNs, external fonts, or assets. Generate and embed SVG diagrams from Python. Include project name, case, assumptions, model inputs, sign convention, report precision, solved diagram, force and reaction tables, worked equilibrium calculations, and verification results. Use readable equations, print CSS, and collapsible details that remain readable in print. Escape user-entered labels and titles and use self-contained safe filenames.

## 6. Validate before delivery

- Benchmark triangle in m and kN. A=(0,0) pin, B=(4,0) vertical roller, C=(2,3), members AB, AC, BC, and a 12 kN downward load at C. Expected Ax=0, Ay=By=6 kN, AB=+4 kN, and AC=BC=−2√13 kN in the tension-positive convention. Verify a cut isolating C and compare with the joints solution.
- Test a second, nonsymmetric analytical example with an inclined roller and angled load. Test a supported model with more than three reaction components whose joint system is unique, an exact joint zero-force case, SI/US unit equivalence, near-zero classification, and multiple load case isolation.
- Test singular geometry that passes the count check, insufficient restraints, redundant forces, near-singular cases, duplicate members, disconnected inputs, and an invalid section. Confirm that blocked analyses never produce a solved report.

## 7. Deliverables and execution

Implement the full repository with `app.py`, focused Python modules for the model, solver, visuals, worked equations and report generation, a dependency file, tests, example projects, and a README. Include install/run commands such as `python -m pip install -r requirements.txt`, `python -m streamlit run app.py`, and `python -m pytest`. Build the solver and analytic benchmarks first, then the editor and report. Report what was implemented, the actual test results, and any practical interaction limitations.
