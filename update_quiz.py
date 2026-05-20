import json
import random

questions = [
    # Lec 3
    {"q": "At the molecular/atomic level, the size of the particle (a) compared to the wavelength (λ) is ___________.", "c": "Much smaller (a << λ)", "w": ["Approximately equal (a ≈ λ)", "Much larger (a >> λ)", "Exactly the same"]},
    {"q": "An electron transitions to a higher energy level solely when the absorbed photon's energy ___________.", "c": "Matches the exact energy gap between the levels", "w": ["Is greater than the energy gap", "Is less than the energy gap", "Matches the kinetic energy of the atom"]},
    {"q": "Rayleigh scattering is characterized by ___________.", "c": "No change in photon energy or wavelength", "w": ["A complete loss of photon energy to heat", "An increase in photon wavelength", "An electron dropping to a lower energy state"]},
    {"q": "The shift in energy during Raman scattering occurs because the electron ___________.", "c": "Relaxes back to a different vibrational level than its starting point", "w": ["Reverses its spin direction completely", "Is ejected from the atom completely", "Absorbs a second photon simultaneously"]},
    {"q": "During stimulated emission, the emitted photon is perfectly identical to the incident photon in terms of ___________.", "c": "Energy, phase, direction, and polarization", "w": ["Energy and phase only", "Direction and polarization only", "Energy only"]},
    {"q": "For laser amplification to succeed, the system must achieve ___________.", "c": "Population Inversion", "w": ["Thermal equilibrium", "Spontaneous decay", "Complete photon absorption"]},
    {"q": "Unlike elastic scattering, Raman scattering involves ___________.", "c": "A change in the wavelength of the scattered light", "w": ["No energy exchange with the molecule", "Complete absorption of the light", "Only macroscopic particles"]},
    {"q": "A spontaneous emission event happens when an electron ___________.", "c": "Drops to a lower energy level independently, releasing a photon in a random direction", "w": ["Is forced by an incoming photon to emit light", "Absorbs heat and jumps to a higher state", "Collides with another atom"]},
    {"q": "Bulk interactions like refraction typically dominate when the particle size (a) is ___________.", "c": "Approximately equal to or greater than the wavelength (λ)", "w": ["Much smaller than the wavelength", "Approaching zero", "Less than the photon's amplitude"]},
    {"q": "Optical scattering in biological tissue primarily occurs because of ___________.", "c": "Mismatches in refractive indices between cellular components", "w": ["Complete absorption by melanin", "The high temperature of the tissue", "Magnetic fields within the cells"]},
    {"q": "In elastic scattering events, the scattered photon ___________.", "c": "Retains its original energy", "w": ["Loses energy to the tissue", "Gains energy from the tissue", "Is converted into an electron"]},

    # Lec 4
    {"q": "Snell's Law predicts that light moving into a medium with a higher refractive index will ___________.", "c": "Bend towards the normal", "w": ["Bend away from the normal", "Travel in a perfectly straight line", "Reflect completely back"]},
    {"q": "The Law of Reflection states that the incident angle (θi) and reflected angle (θr) are ___________.", "c": "Exactly equal", "w": ["Inversely proportional", "Unrelated to each other", "Dependent on the material's color"]},
    {"q": "The imaginary part (n_i) of the complex refractive index formula directly quantifies ___________.", "c": "Absorption", "w": ["Refraction", "Transmission", "Scattering"]},
    {"q": "The real part (n_r) of the complex refractive index dictates the medium's ___________.", "c": "Refraction and scattering properties", "w": ["Absorption properties only", "Heat generation rate", "Electrical conductivity"]},
    {"q": "The reflectance (R) between air and a tissue at normal incidence is calculated using the formula ___________.", "c": "R = (n-1)² / (n+1)²", "w": ["R = n * sin(θ)", "R = I_0 * e^(-αx)", "R = hc/λ"]},
    {"q": "Bulk absorption in a semiconductor requires the incident photon to have energy ___________.", "c": "Equal to or greater than the band gap", "w": ["Lower than the band gap", "Exactly zero", "Equal to the kinetic energy of the nucleus"]},
    {"q": "A 'hole' is created in the Valence Band when ___________.", "c": "An electron absorbs a photon and jumps to the Conduction Band", "w": ["A proton is ejected", "The material is cooled down", "Two electrons collide"]},
    {"q": "The exponential decrease in light intensity as it travels through tissue is governed by ___________.", "c": "Beer-Lambert Law", "w": ["Snell's Law", "Planck's Equation", "Law of Reflection"]},
    {"q": "In the formula I_T = I_0 * e^(-αx), the term 'α' specifically represents the ___________.", "c": "Absorption coefficient", "w": ["Refractive index", "Wavelength", "Incident intensity"]},
    {"q": "Melanin is a significant absorber of ___________.", "c": "UV and visible light", "w": ["Radio waves", "Microwaves", "Far-infrared only"]},
    {"q": "Biological tissues feature an 'Optical Window' in the Near-Infrared (NIR) region because ___________.", "c": "Absorption by water and hemoglobin is at a minimum", "w": ["Melanin absorbs NIR perfectly", "Tissue is completely transparent like glass", "NIR causes high-energy ionization"]},
    {"q": "Total Internal Reflection occurs when light travels from a high-index medium to a low-index medium at an angle ___________.", "c": "Greater than the critical angle", "w": ["Less than the critical angle", "Exactly 0 degrees", "Exactly 90 degrees"]},
    {"q": "Refraction at a tissue boundary is primarily caused by ___________.", "c": "A change in the speed of light between the two media", "w": ["Absorption of photons by the tissue", "The temperature difference", "Magnetic field interference"]},
    {"q": "The 'band gap' (Eg) of an insulator is ___________ compared to a semiconductor.", "c": "Much larger", "w": ["Much smaller", "Exactly the same", "Zero"]},
    {"q": "The penetration depth (δ) of light in tissue is defined as the distance at which the intensity drops to ___________.", "c": "1/e (~37%) of its initial value", "w": ["50% of its initial value", "0%", "10% of its initial value"]},

    # Lec 5 (Jablonski & Spectroscopy)
    {"q": "The symbol S0 in the Jablonski diagram designates the ___________.", "c": "Ground singlet state", "w": ["First excited triplet state", "Conduction band", "Ionization level"]},
    {"q": "A Triplet state differs from a Singlet state primarily because it features ___________.", "c": "Unpaired (parallel) electron spins", "w": ["Paired (opposite) electron spins", "Zero total spin", "Only protons"]},
    {"q": "Fluorescence involves a radiative transition between energy states of ___________.", "c": "The same multiplicity (e.g., S1 to S0)", "w": ["Different multiplicities (e.g., T1 to S0)", "Vibrational levels exclusively", "Nuclear states"]},
    {"q": "The typical timescale for Fluorescence emission is roughly ___________.", "c": "10^-9 to 10^-7 seconds", "w": ["Milliseconds to hours", "Seconds to minutes", "10^-15 seconds"]},
    {"q": "Phosphorescence is defined by a radiative transition between states of ___________.", "c": "Different multiplicity (e.g., T1 to S0)", "w": ["The same multiplicity", "The ground state only", "Conduction and valence bands"]},
    {"q": "Phosphorescence has a much longer lifetime than fluorescence because the transition is ___________.", "c": "Spin-forbidden", "w": ["Spin-allowed", "Dependent on extreme heat", "Traveling a longer physical distance"]},
    {"q": "Internal Conversion (IC) describes ___________.", "c": "A non-radiative transition between electronic states of the SAME multiplicity", "w": ["A radiative transition between S1 and S0", "A non-radiative transition between DIFFERENT multiplicities", "The emission of a photon"]},
    {"q": "Intersystem Crossing (ISC) is the pathway responsible for transitioning from ___________.", "c": "A singlet state to a triplet state", "w": ["A triplet state to a singlet ground state radiatively", "S2 to S1", "S0 to S1"]},
    {"q": "Energy dissipated via Vibrational Relaxation is typically released into the environment as ___________.", "c": "Heat (kinetic energy)", "w": ["X-ray photons", "Visible light", "Microwave radiation"]},
    {"q": "The Stokes Shift refers to the empirical observation that emission wavelengths are generally ___________.", "c": "Longer than excitation wavelengths", "w": ["Shorter than excitation wavelengths", "Exactly equal to excitation wavelengths", "In the ultraviolet range exclusively"]},
    {"q": "The primary physical cause of the Stokes Shift is ___________.", "c": "Energy loss via Vibrational Relaxation before emission", "w": ["The gain of energy from the surrounding solvent", "Constructive interference of light waves", "The Doppler effect"]},
    {"q": "According to Kasha's Rule, photon emission generally originates from the ___________.", "c": "Lowest vibrational level of the first excited state (S1 or T1)", "w": ["Highest excited vibrational level", "Second excited state (S2)", "Ground state (S0)"]},
    {"q": "Quantum Yield (Φ) is fundamentally a ratio representing ___________.", "c": "The number of photons emitted divided by the number of photons absorbed", "w": ["The energy of the emitted photon over its wavelength", "The speed of light in vacuum over the speed in the medium", "Total heat generated versus light emitted"]},
    {"q": "The Excitation Filter in a fluorescence microscope is designed to ___________.", "c": "Transmit only the specific wavelength needed to excite the fluorophore", "w": ["Magnify the fluorescence signal", "Block the excitation light from reaching the detector", "Split the emission into a spectrum"]},
    {"q": "A Dichroic Mirror in an epi-fluorescence microscope functions by ___________.", "c": "Reflecting short excitation wavelengths and transmitting long emission wavelengths", "w": ["Absorbing all incoming light", "Reflecting all light regardless of wavelength", "Refracting light to increase magnification"]},
    {"q": "The Emission (Barrier) Filter plays the critical role of ___________.", "c": "Blocking scattered excitation light to reveal the faint fluorescence", "w": ["Generating the excitation beam", "Reversing the Stokes shift", "Cooling the biological sample"]},
    {"q": "A widely used broad-spectrum light source for exciting fluorophores in microscopy is the ___________.", "c": "Mercury arc lamp", "w": ["Tungsten-halogen lamp", "Infrared LED", "He-Ne laser"]},
    {"q": "DAPI is a well-known biological fluorophore typically used for staining ___________.", "c": "DNA (Nucleus)", "w": ["Mitochondria", "Cell membranes", "Proteins directly"]},
    {"q": "Photobleaching is an irreversible process causing the ___________.", "c": "Permanent loss of fluorescence due to photon-induced chemical damage", "w": ["Temporary dimming of fluorescence", "Conversion of a fluorophore into a phosphorescent molecule", "Cleaning of the optical lenses"]},
    {"q": "Epi-fluorescence microscopy is characterized by ___________.", "c": "Passing both excitation and emission light through the same objective lens", "w": ["Using completely separate lenses for excitation and observation", "Bypassing the use of optical lenses entirely", "Relying on transmitted light through the sample"]},
    {"q": "A Spectrometer is primarily an instrument designed to ___________.", "c": "Measure the intensity of light as a function of its wavelength", "w": ["Magnify cellular structures", "Generate high-power coherent laser beams", "Determine the speed of light in tissue"]},
    {"q": "The Entrance Slit of a spectrometer governs the amount of light entering and directly impacts the ___________.", "c": "Spectral resolution", "w": ["Focal length", "Refractive index of the grating", "Scattering coefficient"]},
    {"q": "Narrowing the entrance slit of a spectrometer will typically lead to ___________.", "c": "Higher spectral resolution but lower signal intensity", "w": ["Lower resolution and lower intensity", "Higher intensity and lower resolution", "No change in resolution or intensity"]},
    {"q": "The Collimating Mirror in a spectrometer ensures that the light rays are ___________.", "c": "Parallel before they strike the diffraction grating", "w": ["Focused into a tight spot on the detector", "Split into a rainbow of colors", "Absorbed completely"]},
    {"q": "The dispersion of light into its constituent wavelengths is performed by the ___________.", "c": "Diffraction grating", "w": ["Collimating mirror", "Entrance slit", "Detector array"]},
    {"q": "A Diffraction Grating relies on thousands of microscopic grooves to separate light via ___________.", "c": "Interference", "w": ["Absorption", "Total internal reflection", "Chemical reactions"]},
    {"q": "To record the entire spectrum simultaneously, modern spectrometers place a ___________ at the focal plane.", "c": "CCD or CMOS array detector", "w": ["Single photodiode", "Prism", "Eyepiece"]},
    {"q": "Unlike a spectrophotometer, a simple spectrofluorometer typically requires ___________.", "c": "Two monochromators (one for excitation, one for emission)", "w": ["Only one monochromator", "No diffraction gratings at all", "Only an absorption filter"]},
    {"q": "If a molecule undergoes Intersystem Crossing, it must transition between states with ___________.", "c": "Different spin multiplicities", "w": ["The exact same energy", "Identical spin directions", "No vibrational levels"]},
    {"q": "Phosphorescence is highly unlikely in biological samples under normal conditions because ___________.", "c": "Triplet states are easily quenched by oxygen or collisions", "w": ["Biological tissues don't absorb light", "Water blocks all phosphorescence", "The Stokes shift is too small"]},

    # Lec 8 (Lasers)
    {"q": "The 'S' in the acronym LASER stands for ___________.", "c": "Stimulated", "w": ["Spontaneous", "Scattered", "Synchronized"]},
    {"q": "Which property describes a laser beam's ability to maintain a tight, non-spreading path over long distances?", "c": "Highly Directional", "w": ["Monochromatic", "Coherence", "Micro-focusable"]},
    {"q": "A laser is termed 'Monochromatic' because it ___________.", "c": "Emits light of a single wavelength or a very narrow spectral band", "w": ["Contains all colors of the visible spectrum", "Only emits in the infrared region", "Changes color based on temperature"]},
    {"q": "The property that allows a laser to act as an 'optical scalpel' with massive energy density is its ability to be ___________.", "c": "Micro-focusable", "w": ["Continuous", "Scattered", "Incoherent"]},
    {"q": "Laser light exhibits 'Coherence', meaning all photons share the exact same ___________.", "c": "Phase, frequency, and direction", "w": ["Amplitude, mass, and charge", "Speed and absorption rate", "Scattering angle"]},
    {"q": "The 'Active Medium' in a laser is the component that ___________.", "c": "Determines the specific wavelength of the emitted laser light", "w": ["Provides the external electrical energy", "Reflects the light back and forth", "Cools the system down"]},
    {"q": "The primary goal of the 'Pumping Source' is to ___________.", "c": "Excite atoms to achieve Population Inversion", "w": ["Absorb the generated laser beam", "Focus the beam into a tiny spot", "Maintain thermal equilibrium"]},
    {"q": "The 'Output Coupler' in a laser cavity is essentially a ___________.", "c": "Partially reflective mirror that allows a portion of light to escape", "w": ["100% reflective mirror", "Lens that focuses the beam", "Gas tube housing the medium"]},
    {"q": "Which laser utilizes a gas mixture and emits at 10,600 nm in the mid-infrared region?", "c": "CO₂ Laser", "w": ["Nd:YAG Laser", "Argon-ion Laser", "Ti:Sapphire Laser"]},
    {"q": "The CO₂ laser is exceptionally good at superficial cutting and vaporization because its 10,600 nm wavelength is ___________.", "c": "Intensely absorbed by water in the tissue", "w": ["Reflected by biological tissue completely", "Absorbed primarily by melanin", "Highly scattered rather than absorbed"]},
    {"q": "Compared to the CO₂ laser, the Nd:YAG laser (1064 nm) penetrates tissue ___________.", "c": "Much deeper, due to lower water absorption", "w": ["Much less deeply", "Exactly the same", "Not at all, it reflects completely"]},
    {"q": "A KTP laser (532 nm, green) is created by passing a 1064 nm Nd:YAG beam through a non-linear crystal. This process is called ___________.", "c": "Second Harmonic Generation (Frequency Doubling)", "w": ["Intersystem Crossing", "Stimulated Emission", "Spontaneous decay"]},
    {"q": "The hallmark advantage of a liquid Dye Laser is its ___________.", "c": "Broad tunability across many wavelengths", "w": ["Extreme compactness", "Zero maintenance requirement", "Ability to cut through steel"]},
    {"q": "Which laser is the dominant source for generating ultra-short femtosecond pulses used in multiphoton microscopy?", "c": "Ti:Sapphire Laser", "w": ["He-Ne Laser", "Dye Laser", "Argon-ion Laser"]},
    {"q": "Semiconductor Diode Lasers stand out among other laser types due to their ___________.", "c": "Extremely high electrical-to-optical efficiency and compact size", "w": ["Requirement for massive water cooling systems", "Inability to be used in medicine", "Emission restricted to the UV range"]},
    {"q": "A 'Continuous Wave' (CW) laser delivers its energy ___________.", "c": "In a steady, uninterrupted output over time", "w": ["In nanosecond bursts", "In femtosecond flashes", "Only when manually triggered pulse by pulse"]},
    {"q": "Q-switched lasers are specifically engineered to produce ___________.", "c": "Nanosecond pulses with extremely high peak power", "w": ["Continuous beams of low power", "Femtosecond pulses exclusively", "A perfectly white broad spectrum"]},
    {"q": "The primary dermatological use for Q-switched Nd:YAG lasers is ___________.", "c": "Tattoo and pigment removal via photomechanical fragmentation", "w": ["Continuous tissue welding", "Vaporizing large surface tumors", "Cauterizing major arteries"]},
    {"q": "For a fixed amount of pulse energy, decreasing the pulse duration will result in ___________.", "c": "A drastic increase in Peak Power", "w": ["A decrease in Peak Power", "No change to Peak Power", "A shift in the wavelength"]},
    {"q": "Modern Solid-state 488 nm lasers have largely replaced bulky Argon-ion lasers by utilizing ___________.", "c": "Intracavity frequency doubling of a near-IR source", "w": ["Liquid dyes that are frequently replaced", "High-pressure gas tubes", "Radioactive isotopes"]},
    {"q": "An Optical Parametric Oscillator (OPO) replaces dye lasers by offering solid-state tunability. It works by converting one pump photon into ___________.", "c": "Two photons (Signal and Idler) of different, tunable wavelengths", "w": ["Heat and sound waves", "An electron and a hole", "A single photon of doubled frequency"]},
    {"q": "A Free Electron Laser (FEL) is unique because it lacks a conventional active medium, relying instead on ___________.", "c": "High-speed electrons oscillating in a magnetic field", "w": ["A highly concentrated liquid dye", "A solid crystal of ruby", "A sealed tube of noble gases"]},
    {"q": "In a laser, 'Population Inversion' implies that the number of atoms in the excited state is ___________ the number in the ground state.", "c": "Greater than", "w": ["Less than", "Exactly equal to", "Unrelated to"]},
    {"q": "Mode-locked lasers produce pulses in the range of ___________.", "c": "Picoseconds to femtoseconds", "w": ["Nanoseconds", "Milliseconds", "Seconds"]},
    {"q": "Excimer lasers are predominantly used in LASIK eye surgery because they emit in the ___________.", "c": "Ultraviolet range, allowing precise corneal ablation", "w": ["Infrared range, causing deep thermal heating", "Visible range, ensuring perfect alignment", "Microwave range"]},
    {"q": "A 'Superpulsed' CO₂ laser mode is highly effective for skin resurfacing because it ___________.", "c": "Prevents excessive thermal damage to surrounding tissue", "w": ["Melts the tissue continuously", "Operates entirely silently", "Doesn't require electricity"]},
    {"q": "Which parameter directly defines the 'color' of the laser beam?", "c": "Wavelength", "w": ["Power", "Pulse Duration", "Beam divergence"]},
    {"q": "Low-level laser therapy (LLLT), often utilizing diode lasers, is primarily aimed at ___________.", "c": "Promoting wound healing and pain relief without thermal destruction", "w": ["Vaporizing large tumors", "Shattering kidney stones", "Removing dark tattoos"]},
    {"q": "The concept of 'Thermal Confinement' in laser surgery is achieved by using a laser pulse duration that is ___________.", "c": "Shorter than the thermal relaxation time of the target tissue", "w": ["Longer than the thermal relaxation time", "Exactly one second", "Continuous wave"]},
    {"q": "Which type of pumping is typically used for a Diode (Semiconductor) laser?", "c": "Direct electrical current injection", "w": ["Optical flashlamps", "Chemical reactions", "Radio frequency fields"]}
]

# Randomize the quiz!
quiz_json = []
for q in questions:
    options = q['w'] + [q['c']]
    ans_idx = len(options) - 1 # Always the last one, because we'll dynamically shuffle in JS anyway!
    quiz_json.append({
        "q": q['q'],
        "opts": options,
        "ans": ans_idx
    })

# Format nicely
output = "        const quizData = [\n"
for idx, q_dict in enumerate(quiz_json):
    q_str = json.dumps(q_dict['q'], ensure_ascii=False)
    opts_str = json.dumps(q_dict['opts'], ensure_ascii=False)
    output += f"            {{ q: {q_str}, opts: {opts_str}, ans: {q_dict['ans']} }}"
    if idx < len(quiz_json) - 1:
        output += ",\n"
    else:
        output += "\n"
output += "        ];"

# Read target file and replace block
try:
    with open(r'C:\\Users\\LOQ\\Downloads\\electrolyte_presentation_full_code\\comprehensive_quiz.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the bounds
    start_str = "const quizData = ["
    end_str = "];\n\n        // Shuffle questions"
    
    start_idx = content.find(start_str)
    end_idx = content.find(end_str)
    
    if start_idx != -1 and end_idx != -1:
        new_content = content[:start_idx] + output + "\n\n        // Shuffle questions" + content[end_idx + len(end_str):]
        # Make sure we update the progress text as well
        import re
        new_content = re.sub(r'>63 English MCQs<', f'>{len(quiz_json)} English MCQs<', new_content)
        new_content = re.sub(r'Question 1 / 63', f'Question 1 / {len(quiz_json)}', new_content)
        new_content = re.sub(r'Question 1 / 50', f'Question 1 / {len(quiz_json)}', new_content)
        new_content = re.sub(r'50 English MCQs', f'{len(quiz_json)} English MCQs', new_content)
        
        with open(r'C:\\Users\\LOQ\\Downloads\\electrolyte_presentation_full_code\\comprehensive_quiz.html', 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Success! Inserted {len(quiz_json)} questions.")
    else:
        print("Failed to find boundaries.")
except Exception as e:
    print(f"Error: {e}")
