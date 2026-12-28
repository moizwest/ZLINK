#!/usr/bin/env python3
"""Build the zlink.ae service and area pages.

Every claim here must exist in the Z-Link office record (website copy approved by the MD,
completed projects only, no manufacturer-approval or Civil Defence-approval claims).
Run from the repo root:  python3 tools/build_pages.py
"""
import json, os, html

SITE = "https://zlink.ae"
ORG_ID = SITE + "/#org"
PHONE_M, PHONE_M_TXT = "+971559495833", "+971 55 949 5833"
PHONE_L, PHONE_L_TXT = "+97143861940", "+971 4 386 1940"
EMAIL = "info@zlink.ae"
ADDRESS = "Office 201, Bay Square, Business Bay, Dubai, UAE"
U = "https://images.unsplash.com/"
UQ = "?auto=format&fit=crop&w=1400&q=70"

PROJECTS = {
    "dwc": ("Epoxy flooring · Dubai South", "Airport vehicle parking bay, 1,900 m²",
            "Anti-slip epoxy with aggregate broadcast at Al Maktoum International Airport (DWC), delivered as specialist subcontractor.",
            "/assets/projects/dwc-1.webp", "Z-Link crew laying anti-slip epoxy at an airport parking bay in Dubai South"),
    "enpi": ("Epoxy flooring · Industrial Area 5, Sharjah", "Film factory warehouse, 1,250 m²",
             "Industrial epoxy floor for a film manufacturer's warehouse, completed in 2025.",
             "/assets/projects/enpi-1.webp", "Finished glossy epoxy floor in a Sharjah factory warehouse"),
    "cupco": ("Epoxy flooring · Industrial Area 15, Sharjah", "Factory floor upgrade in a live factory",
              "Diamond grinding, epoxy coating and yellow safety line marking inside a working factory.",
              "/assets/projects/cupco-1.webp", "Factory floor with new epoxy and yellow line marking in Sharjah"),
    "steel": ("Industrial coatings · Al Sajaa workshop", "Steel brackets for façade and metal fabricators, 27 MT+",
              "Blast cleaning, Jotun Penguard primers and Hardtop topcoats up to a C5-M specification, with dry-film thickness checked and a coating certificate for every batch.",
              "/assets/projects/steel-1.webp", "Coated steel brackets on drying racks at the Z-Link workshop"),
}

COMMON_FAQ = [
    ("Do you visit the site before quoting?",
     "Yes. We inspect, measure and test on site, then send an itemised quotation naming the system, method and programme. VAT is shown separately."),
    ("Can you work while our building or factory stays open?",
     "Yes. We phase work around live operations, with barricades, signage and permits, and we can plan night or weekend shifts where needed."),
    ("How quickly will you respond?",
     "We aim to reply within 24 working hours with a survey date or a quotation."),
]

SERVICES = [
 dict(slug="waterproofing", name="Waterproofing",
  title="Waterproofing Contractor in Dubai & Sharjah | Z-Link",
  desc="Roof, basement, wet-area and water-tank waterproofing plus leak repair on live buildings in Dubai and Sharjah. Site survey and itemised quotation. Call Z-Link.",
  h1="Waterproofing contractor in Dubai and Sharjah",
  img="photo-1674485169641-bcb2bf6f1df9", alt="Roof waterproofing membrane being applied",
  lead="Roofs, basements, wet areas, water tanks and podiums, plus leak investigation and repair on buildings that stay in use. Our own crews survey, apply and hand over.",
  body=[
   ("Where we waterproof", "We work on warehouse and factory roofs, building podiums and terraces, basements, bathrooms and other wet areas, and water tanks. Many jobs start with a leak: we trace the source on site before proposing a repair, so you pay for the fix the building needs, not a blanket replacement."),
   ("Systems we apply", "We select polyurethane, bituminous or cementitious systems to suit the substrate, exposure and use, and apply them to the manufacturer's specification. Joints, upstands, drains and penetrations get the detailing attention, because that is where most roofs fail."),
   ("How a waterproofing job runs", "Survey and leak investigation, an itemised quotation naming the system and programme, surface preparation, application, then a flood or water test where the detail allows it before handover."),
   ("Who we waterproof for", "We work for facilities managers, property owners, factories and main contractors. In Sharjah that is mostly factory and warehouse roofs in Al Sajaa and Industrial Areas 5, 13 and 15, close to our workshop. In Dubai it ranges from warehouses in Dubai Investments Park and Al Quoz to podiums and car parks on commercial towers, and roofs, terraces and wet areas for villa owners and residential communities."),
   ("Finding the leak before pricing the repair", "Water often appears some distance from where it gets in. It can travel along a slab, a joint or a pipe before it shows on a ceiling. So the survey looks at the whole route: the membrane, joints and upstands, drains and outlets, and every penetration such as pipes, ducts and equipment bases. The quotation then names what failed and the repair for it, whether that is a local repair or a new system over the whole area."),
   ("Roofs on buildings that stay open", "Most of the roofs we work on are over factories, warehouses and occupied buildings that keep running. We phase the roof area by area so only part is open at a time, with barricades, signage and permits, and we can plan night or weekend shifts where needed. Residents and staff below are kept informed at each step."),
   ("Repair the substrate first", "A membrane laid over a broken roof slab or cracked concrete will show the same defect again. Because civil works are also our own trade, damaged concrete and cracks are repaired first and the waterproofing follows in the same programme, by the same team, so nobody waits on another contractor."),
   ("Wet areas and washrooms", "In bathrooms and washrooms the waterproofing sits under the tiles, where nobody sees it until it fails. During a washroom renovation we do the strip-out, drainage and waterproofing before the new finishes go on, and because fit-out is also our trade, the same team finishes the room. That hidden layer is where most washroom leaks are prevented."),
   ("Manufacturer systems", "We apply Sika and Fosroc systems to the manufacturer's specification. Six of our team completed Sika U.A.E.'s Basic Application Training for Sikafloor floor systems on 31 December 2025. That is basic application training: Z-Link is not a Sika approved applicator, and the warranty terms for each job are set out in our quotation."),
   ("Who looks after your job", "The same Z-Link team covers management (commercial, estimating and project control), engineering (site survey, system selection and method statements), safety and QC (inspections, permits and quality checks) and the site crews who apply the system. These are our own employees, not labour hired for the job."),
   ("What to ask any waterproofing contractor", "Where exactly is the water getting in, and how did you find it? Which system are you proposing, by name, and why does it suit this roof or room? How will joints, drains, upstands and penetrations be detailed? Will the area be flood or water tested before handover? Who carries out the work: your own crews or a subcontractor? And what are the warranty terms, in writing? A good quotation answers all of these before you sign."),
  ],
  items=["Roof membranes", "Basement tanking", "Wet areas", "Water tanks", "Podiums and terraces", "Leak investigation and repair", "Concrete and crack repair before waterproofing", "Flood or water testing"],
  projects=[], related=["industrial-coatings", "civil-works", "epoxy-flooring", "fit-out"],
  faq=[("Can you find where my roof is leaking?", "Yes. We inspect the roof, joints, drains and penetrations on site and trace the source before quoting the repair."),
   ("Can you waterproof our warehouse roof while the warehouse keeps working?", "Yes. We phase the roof area by area with barricades, signage and permits, and can plan night or weekend shifts so operations below continue."),
   ("Do you repair the concrete before waterproofing?", "Yes. Damaged concrete and cracks are repaired first, so the new membrane is not laid over a defect. Civil works are our own trade, so both steps run in one programme."),
   ("Do you hold manufacturer approval from Sika?", "No. We apply Sika and Fosroc systems to the manufacturer's specification, and six of our team completed Sika U.A.E.'s Basic Application Training for Sikafloor floor systems on 31 December 2025. Z-Link is not a Sika approved applicator.")]),
 dict(slug="epoxy-flooring", name="Epoxy Flooring",
  title="Epoxy Flooring Contractor in Dubai & Sharjah | Z-Link",
  desc="Epoxy floors for warehouses, factories and car parks in Dubai and Sharjah: grinding, self-levelling and anti-slip finishes, coving and line marking. Own crews.",
  h1="Epoxy flooring contractor in Dubai and Sharjah",
  img="photo-1772305336606-989a457ffbae", alt="Epoxy floor in an industrial building",
  lead="Hard-wearing epoxy floors for car parks, warehouses, factories and food areas, with self-levelling and anti-slip finishes, coving and safety line marking, laid by our own crews.",
  body=[
   ("Floors we lay", "Warehouse and logistics floors, factory production areas, car parks and ramps, walkways and food-area floors. We match the system to the traffic: forklifts and pallet trucks, cars, foot traffic or wet processes."),
   ("Preparation decides the result", "We diamond-grind or otherwise prepare the concrete, repair cracks and joints, then apply primer and the specified build. Anti-slip floors get an aggregate broadcast; coving, line marking and bay marking are finished in the same programme."),
   ("Working in live facilities", "Most of our floors are laid in buildings that keep running. We phase areas so operations continue, with barricades and signage, and plan night or weekend shifts where needed."),
   ("Trained on the system", "Our application team completed Sika U.A.E.'s Basic Application Training for Sikafloor® MultiFlex Traffic 1330 and Sikafloor®-1205 on 31 December 2025. This is basic application training; Z-Link is not a Sika approved applicator."),
  ],
  items=["Warehouses and factories", "Car parks", "Self-levelling", "Anti-slip", "Coving", "Line marking"],
  projects=["dwc", "enpi", "cupco"], related=["industrial-coatings", "waterproofing", "painting"],
  faq=[("Can you lay epoxy while the warehouse is operating?", "Yes. We split the floor into phases so the rest of the building keeps working, and we can schedule night or weekend shifts.")]),
 dict(slug="industrial-coatings", name="Industrial Coatings",
  title="Industrial Coatings & GRP Tank Lining in the UAE | Z-Link",
  desc="Protective and anti-corrosion coatings for tanks, pipework and steel, plus GRP lining. Surface preparation, specified DFT and inspection records. Sharjah workshop.",
  h1="Industrial coatings and GRP lining in the UAE",
  img="photo-1529479627062-5f1f0b88912a", alt="Industrial steel structure with protective coating",
  lead="Protective and anti-corrosion coating systems for storage tanks, pipework, steel structures and plant, and GRP lining, applied at our Al Sajaa workshop in Sharjah or on site.",
  body=[
   ("What we coat", "Storage tanks, pipework, steel structures, brackets and fabricated steel for façade and metal fabricators, and plant items. Water tanks can be lined with GRP."),
   ("How we coat", "Surface preparation including blast cleaning, then primers and topcoats applied to the specified dry-film thickness. DFT is measured and recorded, and we issue inspection records with the work."),
   ("Workshop and site", "Smaller steel items come to our Al Sajaa workshop, where batches are blasted, coated, cured and checked. Tanks, pipework and structures are coated on site."),
  ],
  items=["Storage tanks", "Pipework", "Steel structures", "Surface preparation", "GRP lining", "DFT inspection records"],
  projects=["steel"], related=["waterproofing", "epoxy-flooring", "fire-systems"],
  faq=[("Do you provide coating inspection records?", "Yes. Dry-film thickness is checked and recorded, and on our steel bracket work a coating certificate is issued for every batch.")]),
 dict(slug="civil-works", name="Civil Works",
  title="Civil Works & Concrete Repair in Dubai & Sharjah | Z-Link",
  desc="Concrete repair, crack injection, blockwork, drainage and demolition around occupied buildings in Dubai and Sharjah. Site survey and itemised quotation from Z-Link.",
  h1="Civil works and concrete repair in Dubai and Sharjah",
  img="photo-1685464196387-854858ce0f4f", alt="Concrete repair works on a building",
  lead="Concrete repair, crack injection, blockwork, drainage and demolition, done neatly around occupied spaces by our own civil team.",
  body=[
   ("Typical civil packages", "Spalled and damaged concrete repaired with repair mortars, cracks sealed by resin injection, new blockwork and partitions, drainage replacement and controlled demolition ahead of refurbishment."),
   ("Part of a bigger job", "Civil works often come before waterproofing, flooring or fit-out. Because those trades are also ours, one programme covers the sequence and nobody waits on another contractor."),
   ("Repairs that last", "Before repairing concrete we break out loose and damaged material, treat exposed reinforcement and rebuild the section with repair mortar, so the repair bonds and does not spall again. Cracks are assessed first: live cracks and dormant cracks need different treatment."),
   ("Who we do civil works for", "Facilities managers, property owners, factories and main contractors across Dubai, Sharjah and Abu Dhabi. Typical scopes are spalled concrete on a car park soffit, podium or column, cracks in a slab or wall, new block partitions in a warehouse or office, drainage replacement in a washroom or around a building, and strip-out or demolition before a refurbishment."),
   ("The repair before the finish", "Most finishes fail because of what is underneath them. An epoxy floor laid over cracked or damaged concrete, a membrane laid over a broken roof slab, or paint applied over cracked render will show the same defect again. Because waterproofing, epoxy flooring, painting and fit-out are also our own trades, the civil repair and the new finish are planned together and done in the right order by the same team."),
   ("Drainage and paving", "Blocked, broken or badly laid drainage causes leaks, standing water and paving that sinks or breaks. We replace drainage inside buildings, such as in washroom renovations, and around them, and because hard landscaping is also one of our trades, drainage, kerbs and interlock paving can be rebuilt in the same programme."),
   ("Strip-out and demolition", "Controlled demolition and strip-out of partitions, ceilings, finishes and damaged areas ahead of a refurbishment, a fit-out or reinstatement after fire damage. We protect the parts of the building that stay, control dust and debris, and keep the rest of the premises safe and usable."),
   ("Working in occupied buildings", "Civil work is noisy and dusty, and it usually happens in buildings that stay open. We phase the work in sections, keep working areas separated with barricades and signage, plan noisy work for agreed hours, and leave areas clean and safe at the end of each shift."),
   ("Who carries out the work", "The same Z-Link team covers management (commercial, estimating and project control), engineering (site survey and method statements), safety and QC (inspections, permits and quality checks) and the site crews of masons and fitters. Our sites are staffed by Z-Link employees: our own people turn up to do the work."),
   ("What to ask before you choose a contractor", "Ask for a site visit before the price, an itemised quotation that names the repair method and materials, how the cause of the damage will be dealt with, how the building and its users will be protected, and the warranty terms in writing. A repair price that does not say how the cause is treated cannot be compared fairly with one that does."),
  ],
  items=["Concrete repair", "Crack injection", "Blockwork and partitions", "Drainage", "Demolition and strip-out", "Repairs before waterproofing, flooring and painting"],
  projects=[], related=["waterproofing", "fit-out", "epoxy-flooring"], faq=[("Can you carry out drainage replacement in an occupied building?", "Yes. We plan the work in sections with temporary arrangements so washrooms and facilities stay usable as far as possible."),
   ("Do you repair concrete before waterproofing or an epoxy floor?", "Yes. Damaged concrete and cracks are repaired first, so the new membrane or floor is not laid over a defect. Because waterproofing and epoxy flooring are our own trades, both steps run in one programme."),
   ("Do you treat the rusted steel inside spalled concrete?", "Yes. We break out the loose concrete, treat the exposed reinforcement and rebuild the section with repair mortar so the repair bonds and does not spall again."),
   ("Can you demolish and strip out before a refurbishment?", "Yes. We carry out controlled strip-out and demolition ahead of refurbishment, fit-out or fire reinstatement, protecting the parts of the building that stay and keeping the rest of the premises safe.")]),
 dict(slug="painting", name="Painting",
  title="Interior & Exterior Painting Contractor in Dubai | Z-Link",
  desc="Interior and exterior painting for villas, apartments, towers, offices and restaurants in Dubai: dual-tone facades, feature walls, texture and decorative finishes.",
  h1="Interior and exterior painting contractor in Dubai",
  img="photo-1562259949-e8e7689d7828", alt="Painter working on an interior wall",
  lead="Interior and exterior painting for villas, apartments, towers, offices and restaurants: bold colours, accent and feature walls, texture and decorative finishes, and dual-tone facades.",
  body=[
   ("Exterior repainting", "Villa exteriors and tower facades, including dual-tone schemes. Preparation comes first: cleaning, crack and surface repair, then primer and finish coats suited to UAE sun and heat."),
   ("Interiors and decorative work", "Apartments, offices and restaurants, from full repaints to accent and feature walls, texture paint and Venetian-style plaster finishes."),
   ("Occupied buildings", "We plan access, protection and working hours around residents, tenants and diners, and keep areas clean and safe each shift."),
   ("Paint systems", "On our painting jobs we commonly use Jotun interior and exterior systems, including the Fenomastic and Jotashield ranges, applied to the manufacturer's specification for each surface. We also work with National Paints systems where a specification calls for them."),
   ("Who we paint for", "Villa owners, residential communities and buildings, commercial towers, offices and restaurants, and the facilities managers and property owners who look after them. Typical scopes are a full exterior repaint of a villa or tower, a refresh of common areas in a residential building, a new colour scheme for an office or restaurant, and planned or reactive repainting as part of facilities management work."),
   ("Repairs before the repaint", "Paint fails early when it goes over cracks, loose render or damp. Because civil works and waterproofing are our own trades, the same team that paints can repair cracks and damaged surfaces and deal with the cause of damp first, so the new finish is not covering a problem that will show through again."),
   ("Painting as part of a fit-out", "In an office or washroom fit-out, painting comes near the end of the programme, after partitions, ceilings and joinery and before the final floor finish. When the fit-out is ours, painting is sequenced in the same programme, so the painters start when the previous trade finishes."),
   ("What to ask before you choose a painter", "Ask for a site visit before the price, an itemised quotation naming the paint system and the number of coats, the preparation and repair work included, how the building and its occupants will be protected, and the warranty terms in writing. A price without a named system and preparation method cannot be compared fairly with another."),
  ],
  items=["Tower facades", "Villa exteriors", "Dual-tone schemes", "Common areas", "Offices and restaurants", "Feature walls", "Texture paint", "Decorative finishes"],
  projects=[], related=["civil-works", "fit-out", "waterproofing"], faq=[("Do you repaint whole building facades?", "Yes. We repaint villa exteriors and tower facades, including dual-tone schemes, with access, preparation and protection planned for the building."),
   ("Do you repair cracks before painting?", "Yes. Crack and surface repair is part of our preparation, and because civil works and waterproofing are our own trades we can fix the cause of damp or cracking before the new paint goes on."),
   ("Which paint brands do you use?", "We commonly use Jotun interior and exterior systems, including the Fenomastic and Jotashield ranges, and also work with National Paints systems. The system is named in the quotation."),
   ("Can you paint while residents or staff are in the building?", "Yes. We plan access, protection and working hours around residents, tenants, staff and diners, and keep areas clean and safe at the end of each shift.")]),
 dict(slug="fire-systems", name="Fire Systems",
  title="Fire Pump Lines, Fire Doors & Intumescent Coating | Z-Link",
  desc="Fire pump suction line replacement, fire door overhaul and intumescent coatings in Dubai and Sharjah. Works needing DCD approval are done with DCD-approved partners.",
  h1="Fire pump lines, fire doors and intumescent coatings",
  img="photo-1785682118449-21da8825754d", alt="Fire protection pipework",
  lead="Fire pump suction line replacement, fire door overhaul and fire-rated (intumescent) coatings. Works that need Dubai Civil Defence approval are carried out with DCD-approved partners.",
  body=[
   ("Pipework", "Replacement of fire pump suction lines and fire mains in HDPE or GI, including fittings and valves, planned so the system is out of service for the shortest possible time."),
   ("Fire doors", "Maintenance, coating and general overhaul of fire exit doors and their hardware."),
   ("Intumescent coatings", "Fire-rated intumescent coating of structural steel, applied to the specified thickness."),
   ("Approvals", "Where a scope needs Dubai Civil Defence approval, we deliver it with DCD-approved partners and say so at quotation stage."),
   ("Planning around a live system", "Fire protection has to stay available. We agree the isolation window with the facility team, prepare fittings in advance and restore the system the same day wherever the scope allows."),
   ("Who we work for", "Factories, warehouses, residential and commercial buildings, and the facilities managers and property owners who look after them, across Dubai, Sharjah and Abu Dhabi. Typical scopes are a fire pump suction line that has corroded or started drawing air, a fire main that needs replacing, a set of fire exit doors that need maintenance, coating and overhaul, and structural steel that needs a fire-rated coating."),
   ("When a fire pump suction line needs replacing", "Galvanised iron (GI) suction pipework inside or beside a fire water tank corrodes over time. A common sign is air being drawn in while the pump runs, so the pressure drops and the pump cannot deliver what it should. Replacing the line in HDPE, which does not rust, with new fittings and, where needed, a new foot valve, removes the cause instead of patching a pipe that will fail again."),
   ("How a pipework job runs", "We survey the pump room and tank, confirm the route, sizes, fittings and valves, and send an itemised quotation that states the scope, what is excluded and the time the system will be out of service. Fittings are prepared before the shutdown, the old section is removed, the new line is installed and the pump is run and checked before we leave. Where possible we work from the flange side so the tank does not have to be drained."),
   ("Fire exit door overhaul", "Fire exit doors take daily use and slowly stop doing their job: closers weaken, hinges drop, locks and panic hardware stick, and coatings wear. Our overhaul covers inspection of each door, adjustment and repair of the leaf, frame and hardware, surface preparation and repainting. Every door is listed with its condition and the work done. Where a door or frame has to be replaced or recertified, that work is quoted with DCD-approved partners."),
   ("Intumescent coating of structural steel", "An intumescent coating expands in a fire and slows the steel from heating up. The protection depends on the thickness applied, so the work follows the same discipline as our industrial coatings: surface preparation, a compatible primer, the intumescent coat built up to the specified dry-film thickness, and a sealer or topcoat where the system calls for it. Thickness is measured and recorded as the work proceeds."),
   ("One contractor around the fire works", "Fire system works often sit inside a bigger job, such as a warehouse or office fit-out, a pump room repair or reinstatement after a fire. Civil works, painting, coatings and fit-out are our own trades, so the surrounding work is planned in the same programme, and our own staff are on site."),
   ("What to ask before you choose a contractor", "Ask for a site visit before the price, an itemised quotation that names the pipe material, fittings and valves or the coating system and thickness, how long the system will be out of service, which parts of the work need Civil Defence approval and who will hold it, and the warranty terms in writing. A price that does not say who handles the Civil Defence side cannot be compared fairly with one that does."),
  ],
  items=["Fire mains", "Pump suction lines", "HDPE and GI pipework", "Foot valves and fittings", "Fire exit door overhaul", "Intumescent coatings"],
  projects=[], related=["industrial-coatings", "civil-works", "fit-out"], faq=[("Do you hold Civil Defence approval?", "Works that need Dubai Civil Defence approval are carried out with DCD-approved partners, and we state this at quotation stage."),
   ("Why is my fire pump losing pressure?", "One common cause is a corroded suction line drawing air while the pump runs. We inspect the suction pipework, fittings and foot valve on site and quote the repair, often replacing the line in HDPE."),
   ("Do you have to drain the fire water tank to replace the suction line?", "Not always. Where the layout allows, we remove and replace the line from the pump-side flange so the tank stays full. The survey confirms the method before we quote."),
   ("Can you overhaul fire exit doors in an occupied building?", "Yes. We work door by door so exits stay usable, list each door's condition and the work done, and quote any door or frame replacement that needs Civil Defence approval with DCD-approved partners.")]),
 dict(slug="landscaping", name="Landscaping",
  title="Landscaping & Interlock Paving Contractor in Dubai | Z-Link",
  desc="Soft and hard landscaping in Dubai for villas, communities and campuses: palms and lawns, interlock paving, sports grounds, granite and water features.",
  h1="Landscaping and interlock paving in Dubai",
  img="photo-1734079692160-fcbe4be6ab96", alt="Landscaped garden with palms and paving",
  lead="Soft and hard landscaping for villas, communities and campuses: palms and lawns, interlock paving, sports grounds and water features.",
  body=[
   ("Soft landscaping", "Palms, planting and lawns for villas, residential communities and campuses."),
   ("Hard landscaping", "Interlock paving, edging, granite and other hardscape, sports grounds and water features, built and finished to sit well with the buildings around them."),
   ("Maintenance-friendly design", "We choose planting, paving patterns and edging that suit UAE heat and are practical for the community or facility team to maintain after handover."),
   ("Who we landscape for", "Villa owners, residential communities, campuses, and the facilities managers and property owners who look after them. Typical scopes are new planting and lawns around a villa or community, replacement of tired or broken interlock paving, new walkways and edging, and sports grounds and water features for shared spaces."),
   ("Paving and the work around it", "Interlock paving is only as good as what sits around it. Kerbs, edging and drainage are as important as the blocks, and broken paving is often a sign of a drainage or levels problem underneath. Because civil works are one of our own trades, the same programme can cover drainage, blockwork and concrete repair alongside the paving, so the hardscape is built and finished as one job."),
   ("Working in occupied communities", "Most landscaping happens where people live, study or work. We plan access, working hours and protection around residents and users, keep walkways safe with barricades and signage, and leave areas clean at the end of each shift."),
   ("Part of a greener Dubai", "Dubai's 2040 Urban Master Plan aims to double the emirate's green and recreational space. Every planted courtyard, shaded walkway and sports ground in a community is a small part of that goal, and we build them to last in UAE conditions."),
  ],
  items=["Palms and lawns", "Interlock paving", "Kerbs and edging", "Sports grounds", "Water features", "Hardscape"],
  projects=[], related=["civil-works", "painting", "fit-out"], faq=[("Do you build sports grounds?", "Yes. Sports grounds are part of our hard landscaping scope, along with interlock paving, edging and water features."),
   ("Can you repair broken interlock paving?", "Yes. We survey the area first to find why the paving has moved or broken, such as drainage or levels, then relay or replace the paving and fix the cause so it does not fail again."),
   ("Do you work in residential communities while residents are at home?", "Yes. We phase the work, keep walkways safe with barricades and signage, and agree working hours with the community or facilities team.")]),
 dict(slug="fit-out", name="Turnkey Fit-out",
  title="Turnkey Fit-out & Renovation Contractor in Dubai | Z-Link",
  desc="Turnkey fit-out and renovation in Dubai: offices, washrooms, warehouses and post-fire reinstatement, coordinated by one contractor and handed over ready to use.",
  h1="Turnkey fit-out and renovation in Dubai",
  img="photo-1577412647305-991150c7d163", alt="Fitted-out modern office interior",
  lead="Offices, washrooms, warehouses and post-fire reinstatement, coordinated by one contractor and handed over ready to use.",
  body=[
   ("What we fit out", "Office fit-outs and refurbishments, washroom renovations, warehouse fit-outs and reinstatement after fire damage."),
   ("One contract", "Gypsum, joinery, finishes, flooring, painting and civil works are our own trades; MEP is coordinated within the same programme. You deal with one programme, one standard and one contact."),
   ("Approvals", "We are registered with Concordia for fit-out approvals in JLT and DMCC, and we prepare the drawings and documents a fit-out approval needs."),
   ("Post-fire reinstatement", "After a fire we strip out damaged finishes, repair and clean the structure, and rebuild ceilings, partitions, finishes and services coordination so the space can reopen."),
   ("Office fit-out and refurbishment", "New partitions and gypsum ceilings, joinery, wall finishes, painting and flooring, laid out around how your team works. Refurbishments can be phased floor by floor or zone by zone, so part of the office stays in use while the rest is rebuilt."),
   ("Washroom renovation", "Washrooms are a small space with many trades: strip-out, drainage, waterproofing under the new finishes, tiling and wall finishes, then fixtures. Because civil works and waterproofing are our own trades, the hidden layers are done by the same team that finishes the room, which is where most washroom leaks are prevented."),
   ("Warehouse fit-out", "Offices and partitions inside the warehouse, finishes, painting and an epoxy floor laid by our own flooring crews, with line marking for walkways and forklift routes in the same programme."),
   ("How the trades are sequenced", "A fit-out runs in a set order: strip-out and civil works first, then partitions, ceilings and services coordination, then joinery and finishes, painting and flooring last. Running every step in one programme means each trade starts when the previous one finishes, without waiting on another contractor."),
   ("Who looks after your fit-out", "The same Z-Link team covers management (commercial, estimating and project control), engineering (site survey, system selection and method statements), safety and QC (inspections, permits and quality checks) and the site crews of fitters, masons and painters. Where a project needs a specialist outside our eight trades, we tell you at quotation stage."),
  ],
  items=["Offices", "Washrooms", "Warehouses", "Post-fire reinstatement", "Gypsum and partitions", "Joinery and finishes", "Painting and flooring", "JLT and DMCC approvals"],
  projects=[], related=["civil-works", "painting", "epoxy-flooring"], faq=[("Can you handle the fit-out approval?", "Yes. We are registered with Concordia for fit-out approvals in JLT and DMCC and prepare the approval documents with the fit-out."),
   ("Can you refurbish our office while we keep working?", "Yes. We phase the work zone by zone or floor by floor, keep working areas separated and safe with barricades and signage, and can plan noisy work for evenings or weekends."),
   ("Do you subcontract the fit-out?", "Gypsum, joinery, finishes, flooring, painting and civil works are carried out by our own crews, and MEP is coordinated within the same programme. Any specialist outside our trades is named at quotation stage."),
   ("Can you reinstate a space after a fire?", "Yes. We strip out the damaged finishes, repair and clean the structure, and rebuild ceilings, partitions and finishes so the space can reopen.")]),
]

AREAS = [
 dict(slug="dubai", name="Dubai",
  title="Contractor in Dubai: Waterproofing, Epoxy, Painting | Z-Link",
  desc="Z-Link works across Dubai from Business Bay: waterproofing, epoxy flooring, coatings, civil, painting, fire systems, landscaping and fit-out. Own crews.",
  h1="Technical contractor in Dubai",
  lead="From our office in Business Bay, our crews cover Dubai's industrial areas, communities and towers for all eight of our trades.",
  places="Dubai Investments Park · International City · Al Quoz · Dubai Silicon Oasis · Jumeirah Village Circle · Business Bay · Dubai South",
  projects=["dwc"],
  body=[
   ("Where we work in Dubai", "Our office is Office 201, Bay Square, Business Bay, and our crews cover the whole emirate. Industrial work takes us to Dubai Investments Park, Al Quoz, Dubai Silicon Oasis and Dubai South. Residential and community work takes us to International City, Jumeirah Village Circle and the villa communities around them. Office, tower and fit-out work is often close to home in Business Bay."),
   ("Warehouses, factories and car parks", "In Dubai's industrial areas we lay epoxy floors for warehouses, factories and car parks, waterproof warehouse and factory roofs, and apply protective coatings to tanks, pipework and steel. Most of these buildings keep running while we work, so floors and roofs are phased area by area with barricades, signage and permits, and night or weekend shifts where needed. At Al Maktoum International Airport (DWC) in Dubai South we laid 1,900 m² of anti-slip epoxy with aggregate broadcast on a vehicle parking bay, as specialist subcontractor."),
   ("Villas, communities and residential buildings", "For villa owners, residential communities and the facilities managers who look after them, we repaint villa exteriors and tower facades, including dual-tone schemes, refresh common areas, waterproof roofs, terraces and wet areas, and build or repair landscaping and interlock paving. Work is planned around residents, with safe walkways and clean areas at the end of every shift."),
   ("Offices and commercial towers", "We fit out and refurbish offices, renovate washrooms and repaint interiors in Dubai's commercial towers, phasing the work so part of the office stays in use. We are registered with Concordia for fit-out approvals in JLT and DMCC, and we prepare the drawings and documents a fit-out approval needs."),
   ("Fire systems and Civil Defence", "We replace fire pump suction lines and fire mains, overhaul fire doors and apply intumescent coatings to structural steel. Works that need Dubai Civil Defence approval are carried out with DCD-approved partners, and we say so at quotation stage."),
   ("One contractor for the whole package", "Civil works, waterproofing, flooring, coatings, painting, fire systems, landscaping and fit-out are our own trades. When a Dubai job needs concrete repair before waterproofing, or grinding before an epoxy floor, one programme covers every step. Steel items that need blasting and coating can go to our Al Sajaa workshop in Sharjah, a short drive away."),
  ],
  links=[("/services/epoxy-flooring/", "Epoxy flooring"), ("/services/waterproofing/", "Waterproofing"), ("/services/painting/", "Painting"), ("/services/fit-out/", "Turnkey fit-out"), ("/projects/", "Projects we have delivered"), ("/guides/warehouse-epoxy-flooring/", "Guide: epoxy flooring for warehouses")],
  faq=[("Which parts of Dubai do you cover?", "We work across Dubai, including Dubai Investments Park, International City, Al Quoz, Dubai Silicon Oasis, Jumeirah Village Circle, Business Bay and Dubai South, from our office in Business Bay."),
   ("Can you handle fit-out approvals in JLT and DMCC?", "Yes. We are registered with Concordia for fit-out approvals in JLT and DMCC and prepare the approval drawings and documents as part of the fit-out."),
   ("Do you hold Dubai Civil Defence approval?", "Works that need Dubai Civil Defence approval are carried out with DCD-approved partners, and we state this at quotation stage.")]),
 dict(slug="sharjah", name="Sharjah",
  title="Contractor in Sharjah: Epoxy, Waterproofing, Coatings | Z-Link",
  desc="Z-Link's workshop is in Al Sajaa, Sharjah. Warehouse epoxy flooring, factory roof waterproofing and industrial coatings across Sharjah's industrial areas.",
  h1="Technical contractor in Sharjah",
  lead="Our workshop is in Al Sajaa Industrial Area, so Sharjah's factories and warehouses are a short drive for our crews.",
  places="Al Sajaa · Industrial Areas 5, 13 and 15 · Sharjah city",
  projects=["enpi", "cupco", "steel"]),
]

CSS = "/assets/css/pages.css"

# Per-page sitemap lastmod (default 2026-11-07). Update when a page's content changes.
LASTMOD = {"/services/landscaping/": "2026-11-09", "/projects/": "2026-11-16", "/services/fit-out/": "2026-11-23", "/services/painting/": "2026-11-30", "/areas/dubai/": "2026-12-07", "/services/civil-works/": "2026-12-14", "/services/fire-systems/": "2026-12-21", "/services/waterproofing/": "2026-12-28"}


def e(s):
    return html.escape(s, quote=True)


def page(path, title, desc, h1, crumbs, body_html, schema):
    canon = SITE + path
    nav = ''.join(f'<a href="/services/{s["slug"]}/">{e(s["name"])}</a>' for s in SERVICES)
    svc_foot = ''.join(f'<li><a href="/services/{s["slug"]}/">{e(s["name"])}</a></li>' for s in SERVICES)
    bc = ' <span aria-hidden="true">›</span> '.join(
        (f'<a href="{u}">{e(n)}</a>' if u else f'<span aria-current="page">{e(n)}</span>') for n, u in crumbs)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#0B2A30">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/assets/images/logo.png">
<link rel="icon" type="image/png" href="/assets/images/logo.png">
<link rel="apple-touch-icon" href="/assets/images/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{CSS}">
<script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False)}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap hd">
  <a class="logo" href="/" aria-label="Z-Link home"><img src="/assets/images/logo.webp" alt="Z-Link logo" width="63" height="58"><span>TECHNICAL SERVICES<br>CONTRACTING CO. LLC</span></a>
  <a class="btn" href="/#contact">Request a quote</a>
</div></header>
<nav class="svcnav" aria-label="Services"><div class="wrap">{nav}</div></nav>
<main id="main">
<div class="wrap crumbs">{bc}</div>
{body_html}
<section class="cta"><div class="wrap">
  <h2>Tell us about your site.</h2>
  <p>We aim to reply within 24 working hours with a survey date or a quotation.</p>
  <div class="cta-row"><a class="btn" href="/#contact">Send an enquiry</a><a class="btn line" href="https://wa.me/971559495833">WhatsApp {PHONE_M_TXT}</a><a class="btn line" href="tel:{PHONE_M}">Call</a></div>
</div></section>
</main>
<footer>
  <div class="wrap top">
    <div><img class="fl" src="/assets/images/logo.webp" alt="Z-Link" loading="lazy"><p>Z-Link Technical Services Contracting Co. LLC. Eight technical trades, our own crews, one contract, across the UAE.</p></div>
    <div><h4>Services</h4><ul>{svc_foot}</ul></div>
    <div><h4>Areas</h4><ul><li><a href="/areas/dubai/">Dubai</a></li><li><a href="/areas/sharjah/">Sharjah</a></li><li><a href="/#areas">All areas</a></li><li><a href="/projects/">Projects</a></li><li><a href="/guides/warehouse-epoxy-flooring/">Epoxy flooring guide</a></li><li><a href="/#faq">FAQ</a></li></ul></div>
    <div><h4>Contact</h4><ul><li><a href="tel:{PHONE_M}">{PHONE_M_TXT}</a></li><li><a href="tel:{PHONE_L}">{PHONE_L_TXT}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{e(ADDRESS)}</li></ul></div>
  </div>
  <div class="bar"><div class="wrap"><span>© 2026 Z-Link Technical Services Contracting Co. LLC · Dubai trade licence 1245333</span><span>Stock photography: Unsplash</span></div></div>
</footer>
</body>
</html>
'''


def breadcrumb_schema(crumbs):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": SITE + u} if u else {})}
        for i, (n, u) in enumerate(crumbs)]}


def project_cards(keys):
    if not keys:
        return ''
    cards = ''.join(f'''<article class="proj"><img src="{PROJECTS[k][3]}" alt="{e(PROJECTS[k][4])}" loading="lazy" width="800" height="600">
<div><span class="kicker">{e(PROJECTS[k][0])}</span><h3>{e(PROJECTS[k][1])}</h3><p>{e(PROJECTS[k][2])}</p></div></article>''' for k in keys)
    return f'<section class="block alt"><div class="wrap"><h2>Work we have delivered</h2><div class="projs">{cards}</div><p class="note">Our own site photos. References are available on request with the client\'s permission.</p></div></section>'


def faq_schema(faqs, path):
    return {"@type": "FAQPage", "@id": SITE + path + "#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def faq_html(faqs):
    items = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs)
    return f'<section class="block"><div class="wrap narrow"><h2>Questions clients ask</h2>{items}</div></section>'


def build_service(s):
    path = f'/services/{s["slug"]}/'
    crumbs = [("Home", "/"), ("Services", "/services/"), (s["name"], None)]
    sections = ''.join(f'<h2>{e(h)}</h2><p>{e(p)}</p>' for h, p in s["body"])
    items = ''.join(f'<li>{e(i)}</li>' for i in s["items"])
    rel = ''.join(f'<li><a href="/services/{r}/">{e(next(x["name"] for x in SERVICES if x["slug"] == r))}</a></li>' for r in s["related"])
    body = f'''<section class="hero"><div class="wrap two">
  <div><span class="kicker">{e(s["name"])}</span><h1>{e(s["h1"])}</h1><p class="lead">{e(s["lead"])}</p>
  <div class="cta-row"><a class="btn" href="/#contact">Get a quote</a><a class="btn ghost" href="tel:{PHONE_M}">{PHONE_M_TXT}</a></div></div>
  <img class="heroimg" src="{U}{s["img"]}{UQ}" alt="{e(s["alt"])}" width="1400" height="933" fetchpriority="high">
</div></section>
<section class="block"><div class="wrap two-text">
  <div class="prose">{sections}</div>
  <aside class="box"><h3>Scope</h3><ul class="ticks">{items}</ul><h3>Areas</h3><p>Dubai, Sharjah and Abu Dhabi, close to our Business Bay office and Al Sajaa workshop.</p><h3>Related services</h3><ul>{rel}</ul></aside>
</div></section>
<section class="block alt"><div class="wrap two-text"><div>
  <h2>How we run a {e(s["name"].lower())} job</h2>
  <ol class="steps"><li><strong>Site survey.</strong> We inspect, measure and test on site before pricing anything.</li>
  <li><strong>Quotation.</strong> Itemised scope, named system, method and programme. VAT shown separately.</li>
  <li><strong>Execution.</strong> Our own crews, Monday to Saturday, phased around your operations.</li>
  <li><strong>Handover.</strong> Joint inspection, snag closure and handover documents, with the warranty terms set out in the quotation.</li></ol></div>
  <div><h2>Safe sites, every shift</h2><p>Full PPE on every site, a daily toolbox talk before work starts, a risk assessment and method statement for every scope, and barricades, signage and permits around your operations.</p></div>
</div></section>
{project_cards(s["projects"])}
{faq_html(s["faq"] + COMMON_FAQ)}'''
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": SITE + path + "#service", "name": s["name"], "serviceType": s["name"],
         "description": s["desc"], "url": SITE + path, "provider": {"@id": ORG_ID},
         "areaServed": [{"@type": "City", "name": "Dubai"}, {"@type": "City", "name": "Sharjah"}, {"@type": "City", "name": "Abu Dhabi"}]},
        breadcrumb_schema(crumbs), faq_schema(s["faq"] + COMMON_FAQ, path)]}
    return path, page(path, s["title"], s["desc"], s["h1"], crumbs, body, schema)


def build_area(a):
    path = f'/areas/{a["slug"]}/'
    crumbs = [("Home", "/"), ("Areas", "/#areas"), (a["name"], None)]
    cards = ''.join(f'<a class="svc-card" href="/services/{s["slug"]}/"><h3>{e(s["name"])}</h3><p>{e(s["lead"])}</p></a>' for s in SERVICES)
    faqs = a.get("faq", []) + COMMON_FAQ
    intro = ''
    if a.get("body"):
        secs = ''.join(f'<h2>{e(h)}</h2><p>{e(p)}</p>' for h, p in a["body"])
        lks = ''.join(f'<li><a href="{u}">{e(n)}</a></li>' for u, n in a.get("links", []))
        intro = f'<section class="block"><div class="wrap two-text"><div class="prose">{secs}</div><aside class="box"><h3>Office</h3><p>{e(ADDRESS)}</p><h3>Useful pages</h3><ul>{lks}</ul></aside></div></section>\n'
    body = f'''<section class="hero"><div class="wrap narrow">
  <span class="kicker">Areas we cover</span><h1>{e(a["h1"])}</h1><p class="lead">{e(a["lead"])}</p>
  <p class="places">{e(a["places"])}</p></div></section>
{intro}<section class="block"><div class="wrap"><h2>Our services in {e(a["name"])}</h2><div class="svc-grid">{cards}</div></div></section>
{project_cards(a["projects"])}
{faq_html(faqs)}'''
    schema = {"@context": "https://schema.org", "@graph": [breadcrumb_schema(crumbs), faq_schema(faqs, path)]}
    return path, page(path, a["title"], a["desc"], a["h1"], crumbs, body, schema)


def build_hub():
    path = '/services/'
    crumbs = [("Home", "/"), ("Services", None)]
    cards = ''.join(f'<a class="svc-card" href="/services/{s["slug"]}/"><h3>{e(s["name"])}</h3><p>{e(s["lead"])}</p></a>' for s in SERVICES)
    body = f'''<section class="hero"><div class="wrap narrow"><span class="kicker">What we do</span>
<h1>Eight technical trades. One contract.</h1>
<p class="lead">Many contractors subcontract the technical packages. We keep them in-house, so you deal with one programme, one standard and one warranty contact.</p></div></section>
<section class="block"><div class="wrap"><div class="svc-grid">{cards}</div></div></section>
<section class="block alt"><div class="wrap two-text"><div>
  <h2>Why one contractor for all eight trades</h2>
  <p>Z-Link started more than 15 years ago supplying labour to other contractors. Today we run our own skilled team from a workshop in Al Sajaa, Sharjah, and deliver complete technical packages for facilities managers, factories, property owners and main contractors.</p>
  <p>The engineer who surveys your site is part of the team that builds it. That keeps prices honest, programmes realistic and quality consistent. When a job needs civil repairs before waterproofing, or grinding before an epoxy floor, the same programme covers every step and nobody waits on another contractor.</p>
  <h2>How every job runs</h2>
  <ol class="steps"><li><strong>Site survey.</strong> We inspect, measure and test on site before pricing anything.</li>
  <li><strong>Quotation.</strong> Itemised scope, named system, method and programme. VAT shown separately.</li>
  <li><strong>Execution.</strong> Our own crews, Monday to Saturday, phased around your operations.</li>
  <li><strong>Handover.</strong> Joint inspection, snag closure and handover documents, with the warranty terms set out in the quotation.</li></ol></div>
  <aside class="box"><h3>Where we work</h3><p>Dubai, Sharjah and Abu Dhabi industrial areas, close to our Business Bay office and Al Sajaa workshop.</p><ul><li><a href="/areas/dubai/">Dubai</a></li><li><a href="/areas/sharjah/">Sharjah</a></li></ul>
  <h3>See the work</h3><ul><li><a href="/projects/">Projects we have delivered</a></li><li><a href="/guides/warehouse-epoxy-flooring/">Guide: epoxy flooring for warehouses</a></li></ul></aside>
</div></section>'''
    schema = {"@context": "https://schema.org", "@graph": [breadcrumb_schema(crumbs),
        {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f'{SITE}/services/{s["slug"]}/', "name": s["name"]} for i, s in enumerate(SERVICES)]}]}
    return path, page(path, "Our Services: Eight Technical Trades in the UAE | Z-Link",
                      "Waterproofing, epoxy flooring, industrial coatings, civil works, painting, fire systems, landscaping and turnkey fit-out in Dubai and Sharjah, by our own crews.",
                      "Eight technical trades. One contract.", crumbs, body, schema)


PROJECT_DETAIL = {
    "dwc": ("epoxy-flooring", ["Surface preparation of the parking bay slab", "Epoxy coating with aggregate broadcast for an anti-slip finish", "Work delivered as specialist subcontractor on an airport site"]),
    "enpi": ("epoxy-flooring", ["Industrial epoxy floor across a 1,250 m² warehouse", "Glossy finish suited to a manufacturing warehouse", "Completed in 2025"]),
    "cupco": ("epoxy-flooring", ["Diamond grinding of the existing floor", "Epoxy coating applied inside a working factory", "Yellow safety line marking"]),
    "steel": ("industrial-coatings", ["Blast cleaning of each batch at our Al Sajaa workshop", "Jotun Penguard primers and Hardtop topcoats up to a C5-M specification", "Dry-film thickness checked and a coating certificate issued for every batch"]),
}


PROJECT_FAQ = [
    ("Can we speak to a client about past work?",
     "References are available on request, with the client's permission."),
    ("Are these photos of your own work?",
     "Yes. The project photos on this page are our own site photos from completed jobs. Stock images elsewhere on the site are credited to Unsplash."),
    ("Can you lay an epoxy floor while our factory keeps running?",
     "Yes. Our Industrial Area 15 job was done inside a working factory. We phase areas so operations continue, with barricades and signage, and can plan night or weekend shifts."),
    ("Do you issue coating records?",
     "Yes. On our steel bracket work, dry-film thickness was checked and a coating certificate was issued for every batch."),
] + COMMON_FAQ[2:]


def build_projects():
    path = '/projects/'
    crumbs = [("Home", "/"), ("Projects", None)]
    blocks = ''
    for k, (svc, pts) in PROJECT_DETAIL.items():
        cat, head, desc, img, alt = PROJECTS[k]
        base = img.rsplit('-', 1)[0]
        imgs = ''.join(f'<img src="{base}-{n}.webp" alt="{e(alt)}{", work in progress" if n == 2 else (", detail" if n == 3 else "")}" loading="lazy" width="800" height="600">' for n in (1, 2, 3))
        sname = next(x["name"] for x in SERVICES if x["slug"] == svc)
        lis = ''.join(f'<li>{e(x)}</li>' for x in pts)
        blocks += f'''<article class="case"><div class="case-imgs">{imgs}</div>
<span class="kicker">{e(cat)}</span><h2>{e(head)}</h2><p>{e(desc)}</p>
<h3>What we did</h3><ul class="ticks">{lis}</ul>
<p>Service: <a href="/services/{svc}/">{e(sname)}</a></p></article>'''
    body = f'''<section class="hero"><div class="wrap narrow"><span class="kicker">Recent projects</span>
<h1>Projects we have delivered in Dubai and Sharjah</h1>
<p class="lead">Our own site photos from completed work. Clients are described by type, and references are available on request with their permission.</p></div></section>
<section class="block"><div class="wrap">{blocks}</div></section>
<section class="block alt"><div class="wrap two-text"><div class="prose">
  <h2>What these projects have in common</h2>
  <p>Each job was surveyed on site before it was priced, and each was carried out by our own crews rather than subcontracted. The floors cover very different settings: an airport parking bay delivered as specialist subcontractor, a manufacturer's warehouse, and a factory that kept working while we ground, coated and line-marked its floor. The steel bracket package ran batch by batch through our Al Sajaa workshop with a coating certificate issued for every batch.</p>
  <h2>How we deliver a project like these</h2>
  <ol class="steps"><li><strong>Site survey.</strong> We inspect, measure and test on site before pricing anything.</li>
  <li><strong>Quotation.</strong> Itemised scope, named system, method and programme. VAT shown separately.</li>
  <li><strong>Execution.</strong> Our own crews, Monday to Saturday, phased around your operations, with full PPE, a daily toolbox talk, and a risk assessment and method statement for every scope.</li>
  <li><strong>Handover.</strong> Joint inspection, snag closure and handover documents, with the warranty terms set out in the quotation.</li></ol>
  <h2>Systems used on our floors and coatings</h2>
  <p>We apply Sika, Fosroc and Jotun systems to the manufacturer's specification. Our application team completed Sika U.A.E.'s Basic Application Training for Sikafloor® MultiFlex Traffic 1330 and Sikafloor®-1205 on 31 December 2025. This is basic application training; Z-Link is not a Sika approved applicator. On the steel bracket project we used Jotun Penguard primers and Hardtop topcoats, with dry-film thickness checked on every batch.</p>
  <h2>Sectors we serve</h2>
  <p>We work for facilities managers, property owners, factories and main contractors across the Emirates: industrial and warehouse buildings, commercial towers and car parks, residential communities, logistics and distribution centres, and planned and reactive facilities management works.</p>
  </div>
  <aside class="box"><h3>Where these projects are</h3><ul><li><a href="/areas/dubai/">Dubai</a>: Dubai South</li><li><a href="/areas/sharjah/">Sharjah</a>: Industrial Areas 5 and 15, Al Sajaa</li></ul>
  <h3>Services shown</h3><ul><li><a href="/services/epoxy-flooring/">Epoxy flooring</a></li><li><a href="/services/industrial-coatings/">Industrial coatings</a></li></ul>
  <h3>Planning a warehouse floor?</h3><p><a href="/guides/warehouse-epoxy-flooring/">Read our guide to choosing an epoxy floor for a UAE warehouse.</a></p></aside>
</div></section>
{faq_html(PROJECT_FAQ)}'''
    schema = {"@context": "https://schema.org", "@graph": [breadcrumb_schema(crumbs)]}
    return path, page(path, "Projects: Epoxy Flooring & Industrial Coatings UAE | Z-Link",
                      "Completed Z-Link projects: anti-slip epoxy at Dubai South (DWC), factory and warehouse epoxy floors in Sharjah, and C5-M steel coatings at our Al Sajaa workshop.",
                      "Projects we have delivered in Dubai and Sharjah", crumbs, body, schema)


GUIDE = [
 ("Start with the slab", "An epoxy floor is only as good as the concrete under it. New concrete needs to cure before it is coated, typically around 28 days unless the system specification says otherwise. Moisture rising through the slab is the most common cause of blistering and peeling, so the slab should be checked for moisture before any coating is chosen. Cracks, damaged joints and loose areas are repaired first."),
 ("Preparation decides the result", "The surface is mechanically prepared, usually by diamond grinding or shot blasting, to remove the weak top layer (laitance), old coatings and contamination and to give the primer something to grip. A floor that is only cleaned and painted will not last under warehouse traffic, whatever product is used."),
 ("Match the system to the traffic", "Thin roller-applied coatings suit light foot traffic and dust-proofing. Self-levelling and thicker build systems suit forklifts, pallet trucks and heavy wear, and give a smoother, flatter finish. Ramps, loading areas and wet zones need an anti-slip finish, usually made by broadcasting aggregate into the coating. Hard-wheeled forklift traffic calls for a thicker build than foot traffic."),
 ("Outdoors and in sunlight", "Standard epoxy changes colour (yellows) and loses gloss under direct sunlight. For open car parks, entrances and outdoor areas, a UV-stable topcoat such as polyurethane is normally specified over the epoxy, or a system designed for outdoor exposure is used."),
 ("UAE heat and application", "Temperature and humidity change how long the material stays workable and how fast it cures. In summer, work is often planned for cooler hours, and the manufacturer's limits for substrate and air temperature are followed. Cure times before foot traffic and vehicle traffic come from the product data sheet, so ask your contractor for both before you plan the shutdown."),
 ("Finishing details", "Coving (a curved joint between floor and wall) makes food and clean areas easier to wash. Line marking for walkways, bays and forklift routes is usually done in the same programme. Expansion joints are kept and sealed, not coated over."),
 ("Working in a live warehouse", "Most warehouses cannot close. The floor can be done in phases, area by area, with barricades and signage, and with night or weekend shifts where needed. Agree the phase plan before work starts so stock and racking moves are ready."),
 ("What to ask a contractor", "Ask for a site survey before the price, an itemised quotation naming the system and its thickness, the preparation method, the phasing plan and cure times, and the warranty terms in writing. A price without a named system and preparation method cannot be compared fairly with another."),
]


def build_guide():
    path = '/guides/warehouse-epoxy-flooring/'
    crumbs = [("Home", "/"), ("Guides", None), ("Warehouse epoxy flooring", None)]
    secs = ''.join(f'<h2>{e(h)}</h2><p>{e(p)}</p>' for h, p in GUIDE)
    body = f'''<section class="hero"><div class="wrap narrow"><span class="kicker">Guide</span>
<h1>Epoxy flooring for warehouses in the UAE: what to check before you choose</h1>
<p class="lead">A plain-English guide for facility managers and warehouse owners in Dubai, Sharjah and Abu Dhabi, from the team that lays these floors.</p></div></section>
<section class="block"><div class="wrap two-text"><div class="prose">{secs}</div>
<aside class="box"><h3>Related</h3><ul><li><a href="/services/epoxy-flooring/">Epoxy flooring service</a></li><li><a href="/projects/">Projects we have delivered</a></li><li><a href="/services/industrial-coatings/">Industrial coatings</a></li></ul>
<h3>Need a survey?</h3><p>We inspect, measure and test on site, then send an itemised quotation naming the system, method and programme.</p></aside></div></section>'''
    schema = {"@context": "https://schema.org", "@graph": [breadcrumb_schema(crumbs),
        {"@type": "Article", "headline": "Epoxy flooring for warehouses in the UAE: what to check before you choose",
         "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "datePublished": "2026-11-07", "dateModified": "2026-11-07",
         "mainEntityOfPage": SITE + path}]}
    return path, page(path, "Warehouse Epoxy Flooring Guide for the UAE | Z-Link",
                      "What to check before choosing an epoxy floor for a UAE warehouse: slab moisture, preparation, systems for forklift traffic, sunlight, heat, phasing and quotes.",
                      "Epoxy flooring for warehouses in the UAE: what to check before you choose", crumbs, body, schema)


def main():
    out = [build_hub()] + [build_service(s) for s in SERVICES] + [build_area(a) for a in AREAS] + [build_projects(), build_guide()]
    for path, doc in out:
        d = '.' + path
        os.makedirs(d, exist_ok=True)
        with open(d + 'index.html', 'w', encoding='utf-8') as f:
            f.write(doc)
    urls = ['/'] + [p for p, _ in out]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f'  <url><loc>{SITE}{u}</loc><lastmod>{LASTMOD.get(u, "2026-11-07")}</lastmod></url>')
    sm.append('</urlset>')
    open('sitemap.xml', 'w').write('\n'.join(sm) + '\n')
    print('built', len(out), 'pages;', 'sitemap', len(urls), 'urls')


if __name__ == '__main__':
    main()
