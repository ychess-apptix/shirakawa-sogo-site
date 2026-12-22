"""Prompts for the site illustrations (see ../images.md). Generated in ChatGPT and Gemini, best of the two kept."""

STYLE = ("Same visual style as the previous image: a flat isometric illustration in the style of an architect's drawing set. "
         "Thin, clean navy linework (#223a70); flat fills in indigo (#165e83), pale indigo (#8aafc1), pale blue-grey (#e8eff8) and off-white; "
         "green (#2f7a55) only for plants, earth-brown (#a35f32) only for soil and timber. Off-white background (#fffffc) with a very faint pale "
         "blue-grey grid, soft even daylight, one soft subtle shadow, generous empty space around the subject. Calm and precise. "
         "Any people are small, simplified and faceless. No text, no letters, no numbers, no logos, no watermark.")

# ---- Stand-in photos (labelled 写真はイメージ on the site until the real shoot) ----
# Brand (BRAND.md "Photography"): daylit, honest, worked-in, unhurried. No faces (consent rule): people from behind,
# hands, over the shoulder. No logo in the picture (no mark is approved yet; models garble marks).
# CI shows through colour: deep navy / indigo workwear (#223a70, #165e83), white helmets, natural timber, off-white.
# Leads (16:9) are shown cropped to the 21:8 frame with the title block bottom-right: keep the subject in the middle
# band, left of centre, and leave the lower-right quarter quiet.
PHOTO_STYLE = ("Photorealistic, taken on a real camera, natural soft daylight, honest and unposed everyday detail with real texture "
               "(dust, timber grain, slight wear), muted natural colours with deep navy and indigo accents, calm and unhurried mood, "
               "shot on a 35mm lens, gentle depth of field. Japan, present day. Any workwear is plain deep navy with a white helmet where "
               "relevant. People are seen from behind, as hands, or with faces out of frame. No logos, no text, no signage, no watermark.")
LEAD_SPACE = ("Composition for a wide web banner: keep the main subject in the middle horizontal band, slightly left of centre; "
              "the subject fills about a third of the frame; leave the lower-right quarter calm and uncluttered; generous breathing room at the top and bottom edges.")
CARD_SPACE = ("Composition: the subject fills about a third of the frame, slightly left of centre, with breathing room on all sides; "
              "clean, uncluttered background.")

PHOTO = {
    'R-office': ('16:9', "A bright, small architecture and construction office in Tokyo, no people. A large timber table with rolled drawings, "
                 "an open set of plans, a scale ruler, timber and tile samples and a soil core sample in a clear tube. Tall window with soft morning light, "
                 "white walls, a few plants, shelves of binders.", LEAD_SPACE),
    'R-team': ('16:9', "A team meeting around a timber table in a site office, seen from slightly above: several hands in navy sleeves pointing at a "
               "house plan and a survey drawing, a laptop, a hard hat and a tape measure on the table. Faces are out of frame.", LEAD_SPACE),
    'R-recruit': ('16:9', "Two young construction workers in plain navy workwear and white helmets walking away from the camera across a residential "
                  "building site in early morning light, a timber house frame rising beside them.", LEAD_SPACE),
    'R-mem-construction': ('4:3', "A carpenter in plain navy workwear and a white helmet fixing a timber beam on a house frame, seen from behind and "
                           "slightly to the side, face turned away, sawdust in the light.", CARD_SPACE),
    'R-mem-landscape': ('4:3', "Close-up of a gardener's gloved hands and navy sleeves planting a young shrub in fresh dark soil in a residential front "
                        "garden, a trowel and a stepping-stone path nearby.", CARD_SPACE),
    'R-mem-survey': ('4:3', "A surveyor in plain navy workwear and a white helmet looking through a total station on a tripod on an empty residential "
                     "plot, seen from behind, boundary stakes and neighbouring houses softly out of focus.", CARD_SPACE),
    'R-mem-products': ('4:3', "Hands in navy sleeves checking timber boards and tile samples against a clipboard in a clean, orderly building-materials "
                       "warehouse, shelves of boxed fittings softly out of focus.", CARD_SPACE),
    'R-mem-insurance': ('4:3', "Over-the-shoulder view of an advisor in a navy jacket at a consultation table, back of the head only, explaining "
                        "documents and a house floor plan; the customer is visible only as hands holding a pen. A calm, bright meeting room.", CARD_SPACE),
    'R-benefit': ('4:3', "On-the-job training: an experienced craftsman's hands guiding a younger worker's hands as they use a hand plane on a timber "
                  "board, both in navy sleeves, wood shavings curling, a workshop bench.", CARD_SPACE),
    # Service leads as photos (marketability review, 22 Dec): the first view of each service page, also used on the
    # service list and 事業部. Places and things only, no people, so nothing reads as a staff or customer portrait.
    'R-lead-construction': ('16:9', "A newly completed modern two-storey Japanese timber house seen from the street at a slight three-quarter angle: "
                            "a simple gabled roof in dark grey metal, off-white plaster walls with vertical natural-timber cladding around the entrance, "
                            "large windows, a clean concrete approach and one young tree by the door. A quiet suburban Tokyo street softly behind. No people.", LEAD_SPACE),
    'R-lead-landscape': ('16:9', "The finished front garden and approach of a Japanese detached house: a gently curving path of large flat stepping stones "
                         "through fine gravel and low ground cover, a slim Japanese maple as the symbol tree beside the entrance, low shrubs and a low "
                         "horizontal-slat timber fence, warm late-afternoon light on the leaves. The house wall and door only partly in frame. No people.", LEAD_SPACE),
    'R-lead-survey': ('16:9', "An empty, levelled residential plot in a quiet Japanese neighbourhood in early morning light: bare brown soil, white boundary "
                      "stakes with blue tops at the corners joined by a taut string line, and a survey total station on a tripod in the middle of the plot. "
                      "Neighbouring houses softly out of focus. No people.", LEAD_SPACE),
    'R-lead-products': ('16:9', "A bright, orderly building-materials showroom: neat stacks of pale timber boards, a wall of tile and wood-flooring samples, "
                        "a modern white kitchen unit on display and a timber table with material swatches under a pendant lamp. Clean natural light. "
                        "No people, no brand names.", LEAD_SPACE),
    'R-lead-insurance': ('16:9', "A Japanese two-storey family house on a quiet residential street just after rain, the wet paving reflecting soft early-evening "
                         "light, a warm light on in one window, a small tidy front garden and a bicycle by the door. A calm, safe, looked-after mood. No people.", LEAD_SPACE),
}


def photo_prompt(key):
    ar, subj, space = PHOTO[key]
    return f"Create an image, aspect ratio {ar}. {subj} {space} {PHOTO_STYLE}"


ART = {
    # leads, 16:9
    'L-survey': ('16:9', "A rectangular plot of land shown as a cut-away block, its cut faces revealing layered soil strata. On top: a survey total-station instrument on a tripod, four small boundary stakes at the corners joined by a thin dashed line, and two slim cylindrical boring cores lying beside the block. No house yet."),
    'L-landscape': ('16:9', "A finished two-storey Japanese house with a planted front garden: a stepping-stone approach path to the door, a low timber fence, gravel, low shrubs and one tall symbol tree beside the entrance, all on a cut-away block of ground."),
    'L-products': ('16:9', "Building materials and home fittings arranged neatly on a large flat platform like a site-office display: a stack of timber boards, a pile of roof tiles, a compact kitchen unit, a water heater, a pendant lamp, a wooden chair and a rolled carpet."),
    'L-insurance': ('16:9', "A finished two-storey Japanese house on a cut-away block of ground. Beside it stand a closed document folder and an open repair toolbox. A thin dashed outline arcs over the roof like a protective dome. Calm, everyday weather."),
    # policy, 4:5 portrait
    'P-construction': ('4:5', "A single house shown in two states, side by side merging into each other: on the left a bare timber frame, on the right the same house finished and lived in, a warm light in one window and a table and chairs visible inside. Portrait 4:5 frame."),
    'P-landscape': ('4:5', "A house, its front garden and the street in front of it drawn as one continuous scene, with a young tree beside the door and faint dotted outlines showing how the tree will grow larger over the years. Portrait 4:5 frame."),
    'P-survey': ('4:5', "A vertical stack: at the bottom a cylindrical soil core sample, in the middle a site survey drawing on a sheet of paper, at the top a foundation plan for a house, linked by thin arrows going upward. Portrait 4:5 frame."),
    'P-products': ('4:5', "A table top seen from above at an angle, with material samples laid out in a grid: wood swatches, tile samples, fabric swatches and small fittings. Three of the samples are set slightly apart and marked with small indigo tick marks. Portrait 4:5 frame."),
    'P-insurance': ('4:5', "A finished house at the top, connected by a thin line to a binder of building records in the middle and to an insurance document folder at the bottom, as if one file follows the house through its life. Portrait 4:5 frame."),
    # flows, 4:5 portrait
    'F-construction': ('4:5', "A winding path of seven small isometric stepping tiles rising from bottom to top. Along it, small simple vignettes: a desk with two chairs for a meeting, a site visit with a measuring tape, a drawing board, a document with a pen, a timber frame going up, a magnifying glass over a wall, and a finished house with a small wrench. Portrait 4:5 frame."),
    'F-landscape': ('4:5', "A sequence of four small isometric plots arranged diagonally from bottom-left to top-right showing the same front yard over time: bare soil with stakes, paving and planting in progress, a fresh new garden, and the same garden mature and lush. Portrait 4:5 frame."),
    'F-survey': ('4:5', "A sequence of four small isometric vignettes connected by a thin path from bottom to top: a plot with a survey instrument on a tripod, a boring rig taking a soil core, a desk with a bound report, and a foundation drawing on a drafting board. Portrait 4:5 frame."),
    'F-products': ('4:5', "A sequence of four small isometric vignettes connected by a thin path from bottom to top: a catalogue and samples on a table, boxed goods on a shelf, a small delivery truck, and a kitchen unit installed in a home. Portrait 4:5 frame."),
    'F-insurance': ('4:5', "A sequence of four small isometric vignettes connected by a thin path from bottom to top: a consultation table with two chairs, a document folder being signed, a house with a small crack in the roof, and the same roof repaired with a ladder beside it. Portrait 4:5 frame."),
    # cases, 4:3
    'C-house': ('4:3', "A newly completed two-storey timber house with its front exterior and garden finished: a car port, a paved approach, a low fence and young trees, on a cut-away block of ground."),
    'C-shop': ('4:3', "A cut-away isometric room showing a small restaurant interior after renovation: a counter with stools, a few tables, pendant lights and a kitchen pass-through behind the counter."),
    'C-roof': ('4:3', "A two-storey detached house wrapped in scaffolding, its roof partly re-covered with new panels and one wall freshly repainted, with a ladder and paint tins beside it."),
    'C-garden-old': ('4:3', "A traditional Japanese garden being reworked: the large old pine tree and several big garden stones kept, the area around them now clear gravel with a simple stepping-stone path and low ground cover."),
    'C-office-green': ('4:3', "A small three-storey office building with planters along its front, a row of trees and lawn strip, and a gardener's wheelbarrow and pruning tools set to one side."),
    'C-slope': ('4:3', "A sloped plot of land on a cut-away block, a survey instrument on a tripod on the slope, and dashed lines showing a planned flat platform cut into the hillside."),
    'C-desk': ('4:3', "A desk seen from above at an angle with an old map, a bound survey report, a magnifying glass and a sheet of land-history notes laid out on it."),
    'C-wall': ('4:3', "A cut-away block showing an old stone retaining wall holding back a raised plot, with soil layers visible behind the wall and a small measuring staff leaning against it."),
    'C-interior': ('4:3', "A cut-away isometric room in a new home: a modern kitchen counter, a dining table with chairs, curtains at a window and pendant lights, furnished but uncluttered."),
    'C-supply': ('4:3', "A small flatbed truck loaded with neatly stacked timber and boxed building materials, parked beside a pallet of more boxes."),
    'C-kitchen': ('4:3', "A cut-away isometric room showing a kitchen unit, a water heater on the wall and a toilet in an adjoining small room, each newly replaced, with the old units' outlines drawn faintly in dashed lines."),
    'C-review': ('4:3', "A table top seen from above at an angle with two document folders open side by side, a small stack of household papers and a pen, being sorted into neat piles."),
}
