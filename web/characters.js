/* Kiro and Demi as vector art (SVG), recreated from the design canvas
   (design/reference/Boy.dc.html and Girl.dc.html).
   One drawing per guide; every option is a layer that switches on or off.

   Kiro options:  outfit tonia | tonia-sash | sunday
   Demi options:  outfit dress | white | burgundy
                  coverStyle scarf | lace | tied | cross   (always worn)
                  coverColor white | cream | blue | pink
   Both:          pose wave | point | pray | listen | hear
                  skin light | medium | brown | deep
                  hair curly | straight,  eyes round | almond
                  glasses true | false,   wheelchair true | false (later phase) */

(function () {
  const TONES = {
    light: ['#EBC09E', '#D9A988', '#B9856A'],
    medium: ['#C68A5E', '#B57B52', '#A86E46'],
    brown: ['#A0673F', '#8E5A36', '#7A4A2A'],
    deep: ['#6E4429', '#5E3922', '#4A2C18']
  };
  const COVER = { white: '#FFFFFF', cream: '#F3E9D2', blue: '#CFE3F4', pink: '#F6D3DC' };

  function eyes(o, y) {
    const almond = o.eyes === 'almond';
    const rx = almond ? 9 : 8, ry = almond ? 7 : 10, pr = almond ? 5 : 5.5;
    return `<g class="eyes">
      <ellipse cx="80" cy="${y}" rx="${rx}" ry="${ry}" fill="#FFFFFF"/>
      <ellipse cx="120" cy="${y}" rx="${rx}" ry="${ry}" fill="#FFFFFF"/>
      <circle cx="81" cy="${y + 1}" r="${pr}" fill="#2A1A10"/>
      <circle cx="121" cy="${y + 1}" r="${pr}" fill="#2A1A10"/>
      <circle cx="83" cy="${y - 2}" r="2" fill="#FFFFFF"/>
      <circle cx="123" cy="${y - 2}" r="2" fill="#FFFFFF"/>
    </g>`;
  }

  function glasses(o, y) {
    if (!o.glasses) return '';
    return `<g fill="none" stroke="#3A2A1C" stroke-width="3">
      <circle cx="80" cy="${y}" r="14"/><circle cx="120" cy="${y}" r="14"/>
      <path d="M94 ${y}h12M66 ${y - 2}l-14 -4M134 ${y - 2}l14 -4"/></g>`;
  }

  function arms(o, sleeve, cuff, skin, line, sw) {
    let s = '';
    const p = o.pose || 'wave';
    if (p === 'pray') {
      s += `<path d="M64 140L90 170" stroke="${sleeve}" stroke-width="${sw - 2}" stroke-linecap="round"/>
        <path d="M136 140L110 170" stroke="${sleeve}" stroke-width="${sw - 2}" stroke-linecap="round"/>
        <path d="M100 150c-9 6-11 22-6 30h12c5-8 3-24-6-30z" fill="${skin}" stroke="${line}" stroke-width="1.5"/>`;
      return s;
    }
    // left arm resting
    s += `<path d="M64 138L52 212" stroke="${sleeve}" stroke-width="${sw}" stroke-linecap="round"/>`;
    if (cuff) s += `<path d="M53 204l-2 8" stroke="${cuff}" stroke-width="${sw}"/>`;
    s += `<circle cx="50" cy="222" r="11" fill="${skin}"/>`;
    if (p === 'wave') {
      s += `<g class="wave-arm"><path d="M136 138L168 86" stroke="${sleeve}" stroke-width="${sw}" stroke-linecap="round"/>
        <circle cx="172" cy="74" r="12" fill="${skin}"/>
        <path d="M164 66l-3-8M171 62l-1-9M178 64l2-8" stroke="${skin}" stroke-width="5" stroke-linecap="round"/></g>`;
    } else if (p === 'point') {
      s += `<path d="M136 138L148 66" stroke="${sleeve}" stroke-width="${sw}" stroke-linecap="round"/>
        <circle cx="149" cy="58" r="11" fill="${skin}"/>
        <rect x="146" y="30" width="7" height="26" rx="3.5" fill="${skin}"/>`;
    } else if (p === 'hear') { // trying to hear: hand cupped beside the ear
      s += `<g class="hear-arm"><path d="M136 138L163 150L168 122" fill="none" stroke="${sleeve}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="169" cy="108" r="11.5" fill="${skin}"/>
        <path d="M164 101l-2-9M170 97l0-10M176 100l2-9" stroke="${skin}" stroke-width="5" stroke-linecap="round"/></g>`;
    } else { // listen: right arm down too, hand near the ear is too busy; calm and still
      s += `<path d="M136 138L148 212" stroke="${sleeve}" stroke-width="${sw}" stroke-linecap="round"/>
        <circle cx="150" cy="222" r="11" fill="${skin}"/>`;
    }
    return s;
  }

  // Wheelchair option, seen from the front: two wheels, armrests for the hands, a footplate and small front wheels.
  function chair(o) {
    if (!o.wheelchair) return '';
    const m = '#8E9BC9', d = '#2B3350';
    return `<g class="chair"><path d="M56 262H144" stroke="${m}" stroke-width="5" stroke-linecap="round"/>
      <rect x="35" y="216" width="17" height="74" rx="8.5" fill="${d}" stroke="${m}" stroke-width="3"/><rect x="148" y="216" width="17" height="74" rx="8.5" fill="${d}" stroke="${m}" stroke-width="3"/>
      <path d="M43.500 226v54M156.500 226v54" stroke="${m}" stroke-width="2" stroke-linecap="round" opacity=".7"/>
      <rect x="37" y="208" width="26" height="8" rx="4" fill="${m}"/><rect x="137" y="208" width="26" height="8" rx="4" fill="${m}"/>
      <rect x="66" y="291" width="68" height="6" rx="3" fill="${m}"/><circle cx="62" cy="294" r="5" fill="${d}" stroke="${m}" stroke-width="2"/><circle cx="138" cy="294" r="5" fill="${d}" stroke="${m}" stroke-width="2"/></g>`;
  }

  function kiro(o) {
    o = o || {};
    const t = TONES[o.skin] || TONES.medium;
    const [skin, neck, line] = t;
    const outfit = o.outfit || 'tonia';
    const sunday = outfit === 'sunday';
    const sleeve = sunday ? '#3E7CB1' : '#FBFAF5';
    const cuff = sunday ? '#2F6896' : '#C0392B';
    let s = `<ellipse cx="100" cy="292" rx="56" ry="6" fill="#000" opacity="0.12"/>`;
    if (!sunday) {
      s += `<rect x="76" y="236" width="20" height="48" rx="8" fill="#2E3A59"/>
        <rect x="104" y="236" width="20" height="48" rx="8" fill="#2E3A59"/>
        <ellipse cx="84" cy="288" rx="15" ry="7" fill="#1F1A17"/>
        <ellipse cx="116" cy="288" rx="15" ry="7" fill="#1F1A17"/>
        <path d="M64 130Q100 114 136 130L156 248Q100 260 44 248Z" fill="#FBFAF5" stroke="#DED7CB" stroke-width="2"/>
        <path d="M47 236Q100 248 153 236" fill="none" stroke="#C0392B" stroke-width="5"/>
        <path d="M70 246v-8M66 242h8M100 251v-8M96 247h8M130 246v-8M126 242h8" stroke="#D4A955" stroke-width="2"/>
        <path d="M100 146v36M86 160h28" stroke="#D4A955" stroke-width="9" stroke-linecap="round"/>
        <path d="M100 146v36M86 160h28" stroke="#C0392B" stroke-width="5" stroke-linecap="round"/>`;
      if (outfit === 'tonia-sash') {
        s += `<path d="M68 132L84 126L148 236L132 246Z" fill="#C0392B" stroke="#D4A955" stroke-width="1.5"/>
          <path d="M95 166v10M90 171h10M115 200v10M110 205h10" stroke="#FFD166" stroke-width="2.5"/>`;
      }
    } else {
      s += `<rect x="76" y="196" width="22" height="88" rx="9" fill="#2E3A59"/>
        <rect x="102" y="196" width="22" height="88" rx="9" fill="#2E3A59"/>
        <ellipse cx="86" cy="288" rx="15" ry="7" fill="#1F1A17"/>
        <ellipse cx="114" cy="288" rx="15" ry="7" fill="#1F1A17"/>
        <path d="M64 130Q100 116 136 130L142 206Q100 214 58 206Z" fill="#3E7CB1"/>
        <rect x="60" y="198" width="80" height="9" rx="3" fill="#5B3A22"/>
        <path d="M86 124L100 140L114 124L106 122L100 130L94 122Z" fill="#FFFFFF"/>
        <path d="M100 140v56" stroke="#2F6896" stroke-width="2"/>
        <circle cx="100" cy="154" r="2.2" fill="#FFF"/><circle cx="100" cy="170" r="2.2" fill="#FFF"/><circle cx="100" cy="186" r="2.2" fill="#FFF"/>`;
    }
    s += chair(o);
    s += arms(o, sleeve, cuff, skin, line, 22);
    s += `<rect x="91" y="112" width="18" height="18" rx="6" fill="${neck}"/>
      <circle cx="48" cy="80" r="10" fill="${skin}"/><circle cx="152" cy="80" r="10" fill="${skin}"/>
      <ellipse cx="100" cy="74" rx="50" ry="48" fill="${skin}"/>`;
    if (o.hair === 'straight') {
      s += `<path d="M50 70C44 30 70 18 100 18C132 18 158 30 150 70L146 54L140 60L134 50L126 57L118 48L109 56L100 47L91 56L82 48L74 57L66 50L60 60L54 54Z" fill="#14100E"/>
        <path d="M70 30q30-12 60 0" stroke="#3A3330" stroke-width="3" fill="none" stroke-linecap="round"/>`;
    } else {
      s += `<path d="M50 66C46 30 70 18 100 20C132 18 156 32 150 66C144 52 132 44 120 42C112 50 96 52 82 48C72 54 60 58 50 66Z" fill="#2B1B12"/>
        <path d="M60 46c4-8 12-12 18-10M94 26c8-4 18-2 24 4M124 32c8 2 14 8 16 16" stroke="#46301F" stroke-width="3" fill="none" stroke-linecap="round"/>`;
    }
    s += `<path d="M70 60q10-6 20-1M110 59q10-5 20 1" stroke="#2B1B12" stroke-width="4" fill="none" stroke-linecap="round"/>`;
    s += eyes(o, 77) + glasses(o, 77);
    s += `<path d="M97 86q3 4 6 0" stroke="${line}" stroke-width="2.5" fill="none" stroke-linecap="round"/>
      <circle cx="68" cy="94" r="8" fill="#E8826A" opacity="0.35"/><circle cx="132" cy="94" r="8" fill="#E8826A" opacity="0.35"/>
      <path d="M86 98q14 14 28 0q-14 6-28 0z" fill="#7A2E2E" stroke="#7A2E2E" stroke-width="3" stroke-linejoin="round"/>`;
    return wrap(s, o.label || 'Kiro');
  }

  function demi(o) {
    o = o || {};
    const t = TONES[o.skin] || TONES.medium;
    const [skin, neck, line] = t;
    const outfit = o.outfit || 'dress';
    const cs = o.coverStyle || 'scarf';
    const cc = COVER[o.coverColor] || COVER.white;
    const dress = outfit === 'white' ? '#FBFAF5' : outfit === 'burgundy' ? '#8E2C3C' : '#2A9D8F';
    const hem = outfit === 'white' ? '#D4A955' : outfit === 'burgundy' ? '#6E1F2D' : '#21867A';
    const sleeve = outfit === 'white' ? '#FBFAF5' : outfit === 'burgundy' ? '#F1E6D2' : '#2A9D8F';
    const op = cs === 'lace' ? 0.9 : 1;
    const veilEdge = 'stroke="#000" stroke-opacity="0.12" stroke-width="2"';
    let s = `<ellipse cx="100" cy="292" rx="56" ry="6" fill="#000" opacity="0.12"/>
      <rect x="78" y="232" width="16" height="50" rx="7" fill="${skin}"/>
      <rect x="106" y="232" width="16" height="50" rx="7" fill="${skin}"/>
      <rect x="77" y="262" width="18" height="20" rx="6" fill="#FFFFFF"/>
      <rect x="105" y="262" width="18" height="20" rx="6" fill="#FFFFFF"/>
      <ellipse cx="85" cy="288" rx="14" ry="7" fill="#7A3E2E"/>
      <ellipse cx="115" cy="288" rx="14" ry="7" fill="#7A3E2E"/>
      <path d="M66 130Q100 116 134 130L144 170L160 236Q130 248 100 246Q70 248 40 236L56 170Z" fill="${dress}" ${outfit === 'white' ? 'stroke="#DED7CB" stroke-width="2"' : ''}/>
      <path d="M40 236Q55 228 70 236Q85 228 100 236Q115 228 130 236Q145 228 160 236" fill="none" stroke="${hem}" stroke-width="4"/>
      <path d="M56 170Q100 180 144 170" fill="none" stroke="#FFD166" stroke-width="5"/>`;
    if (outfit === 'burgundy') {
      s += `<path d="M66 130Q78 124 88 126L84 206L56 202L58 170Z" fill="#F1E6D2"/>
        <path d="M134 130Q122 124 112 126L116 206L144 202L142 170Z" fill="#F1E6D2"/>
        <circle cx="85" cy="150" r="2.5" fill="#B08A5A"/><circle cx="84" cy="170" r="2.5" fill="#B08A5A"/><circle cx="84" cy="190" r="2.5" fill="#B08A5A"/>`;
    }
    s += `<path d="M84 124Q100 140 116 124L110 134Q100 142 90 134Z" fill="#FFFFFF"/>`;
    // Head covering: a light church veil (always worn during the liturgy).
    // It rests on top of the hair and hangs loose to the shoulders. It does not wrap the face or the neck:
    // the hair shows at the front and at the sides, and the neck and collar stay open.
    const hairC = o.hair === 'straight' ? '#14100E' : '#2B1B12';
    if (cs === 'tied') { // small scarf tied at the back: no hanging sides, two short ends behind one shoulder
      s += `<path d="M140 104C150 108 158 118 160 130L150 126L152 138C144 130 138 120 136 108Z" fill="${cc}" ${veilEdge}/>
        <path d="M47 66C43 28 72 10 100 10C128 10 157 28 153 66C154 80 150 92 144 100L56 100C50 92 46 80 47 66Z" fill="${cc}" ${veilEdge}/>`;
    } else {
      s += `<path d="M46 64C40 26 70 10 100 10C130 10 160 26 154 64C158 96 166 124 168 150q-4 6-8 0q-4 6-8 0q-4 6-8 0q-4 6-8 0C134 130 136 112 140 96L60 96C64 112 66 130 64 150q-4 6-8 0q-4 6-8 0q-4 6-8 0q-4 6-8 0C34 124 42 96 46 64Z" fill="${cc}" opacity="${cs === 'lace' ? 0.9 : 0.96}" ${veilEdge}/>
        <path d="M40 142C42 120 46 98 50 80M160 142C158 120 154 98 150 80" fill="none" stroke="#000" stroke-opacity="0.16" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0.1 6"/>
        <path d="M54 144C56 126 56 110 56 100M146 144C144 126 144 110 144 100" fill="none" stroke="#000" stroke-opacity="0.07" stroke-width="2.5" stroke-linecap="round"/>`;
    }
    s += chair(o);
    s += arms(o, sleeve, null, skin, line, 20);
    // hair falling beside the face, in front of the veil
    s += o.hair === 'straight'
      ? `<path d="M52 66C46 96 50 118 58 128L72 128L70 96L130 96L128 128L142 128C150 118 154 96 148 66Z" fill="${hairC}"/>`
      : `<path d="M52 66C44 92 46 112 56 124C60 130 68 130 72 124L70 96L130 96L128 124C132 130 140 130 144 124C154 112 156 92 148 66Z" fill="${hairC}"/>`;
    s += `<rect x="92" y="112" width="16" height="16" rx="6" fill="${neck}"/>
      <ellipse cx="100" cy="74" rx="49" ry="47" fill="${skin}"/>`;
    if (o.hair === 'straight') {
      s += `<path d="M50 78C42 34 70 20 100 22C130 20 158 34 150 78L149 60Q100 50 51 60Z" fill="${hairC}"/>`;
    } else {
      s += `<path d="M50 76C42 34 70 20 100 22C132 20 158 36 150 76C146 60 138 50 128 46C116 58 92 62 70 54C62 60 54 66 50 76Z" fill="${hairC}"/>`;
    }
    // Veil, front edge: sits back on the crown so the hair shows under it
    s += `<path d="M47 66C43 28 72 10 100 10C128 10 157 28 153 66C147 43 126 28 100 28C74 28 53 43 47 66Z" fill="${cc}" opacity="${cs === 'lace' ? 0.94 : 1}" ${veilEdge}/>`;
    if (cs === 'lace') { // gold-trim veil: one solid gold line along the front edge
      s += `<path d="M50 61C56 43 77 31 100 31C123 31 144 43 150 61" fill="none" stroke="#C9A24A" stroke-width="2.5" stroke-linecap="round"/>`;
    } else if (cs === 'cross') {
      s += `<path d="M100 12.5v12M95 17.5h10" stroke="#B8892F" stroke-width="5" stroke-linecap="round"/>
        <path d="M100 12.5v12M95 17.5h10" stroke="#E9C46A" stroke-width="2.8" stroke-linecap="round"/>`;
    }
    s += `<path d="M71 62q9-5 18-1M111 61q9-4 18 1" stroke="#2B1B12" stroke-width="3" fill="none" stroke-linecap="round"/>`;
    s += eyes(o, 79);
    s += `<path d="M71 70l-4-4M74 68l-2-5M129 70l4-4M126 68l2-5" stroke="#2B1B12" stroke-width="2" stroke-linecap="round"/>`;
    s += glasses(o, 79);
    s += `<path d="M97 88q3 4 6 0" stroke="${line}" stroke-width="2.5" fill="none" stroke-linecap="round"/>
      <circle cx="68" cy="95" r="8" fill="#E8826A" opacity="0.4"/><circle cx="132" cy="95" r="8" fill="#E8826A" opacity="0.4"/>
      <path d="M87 99q13 12 26 0q-13 5-26 0z" fill="#8E3B3B" stroke="#8E3B3B" stroke-width="3" stroke-linejoin="round"/>`;
    return wrap(s, o.label || 'Demi');
  }

  function wrap(inner, label) {
    return `<svg class="guide" viewBox="0 0 200 300" preserveAspectRatio="xMidYMax meet" role="img" aria-label="${label}" xmlns="http://www.w3.org/2000/svg">${inner}</svg>`;
  }

  window.AgiosGuides = { kiro, demi, TONES, COVER };
})();
