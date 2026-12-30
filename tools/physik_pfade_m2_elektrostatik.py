"""Physik Modul 2, Themengebiet Elektrostatik: Lernpfade „Ladung, Influenz und Coulombkraft“ und „Elektrisches Feld und Kondensator“ (30.12.2026).
Aufgaben ph2-es-*. Animationen elektroskop, coulomb, millikan. Bilder ph-feldbilder, ph-spitze."""
from physik_pfade_lib import Bau
B = Bau(2)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

g_coulomb = [
 {'x': 'Abstand r in cm', 'y': 'F in mN', 'xmax': 10, 'ymax': 40, 'xstep': 2, 'ystep': 10,
  'kurven': [{'f': '36/(x*x)', 'von': 1, 'bis': 10, 'name': 'F = k·Q₁·Q₂/r²'}],
  'marken': [{'x': 1, 'y': 36, 't': '36 mN', 'pos': 'or'}, {'x': 2, 'y': 9, 't': '¼: 9 mN', 'pos': 'or'}, {'x': 3, 'y': 4, 't': '⅑: 4 mN', 'pos': 'or'}],
  'unter': 'Coulombkraft zwischen zwei Ladungen: doppelter Abstand, ein Viertel der Kraft; dreifacher Abstand, ein Neuntel. Dieselbe Form wie das Gravitationsgesetz.'},
]

# =====================================================================================================================
# ELEKTROSTATIK 1: Ladung, Influenz und Coulombkraft
# =====================================================================================================================
T('Warum springt das Konfetti aufs Lineal?', """**Reib ein Kunststofflineal am Pullover und halte es über Konfetti: Die Schnipsel springen hoch und kleben am Lineal.** Das Lineal ist geladen, das Konfetti aber neutral. Was glaubst du: Warum wird etwas Neutrales angezogen?

> **Mini-Experiment:** Kunststofflineal am Wollpullover reiben. Konfetti, ein dünner Wasserstrahl aus dem Hahn, eine leere Getränkedose am Tisch (rollt dem Lineal nach).

[[Klick]]

Beim Reiben gehen **Elektronen** von der Wolle auf das Lineal über: Das Lineal hat Elektronenüberschuss (negativ), die Wolle Elektronenmangel (positiv). Die Gesamtladung bleibt gleich, sie wird nur **getrennt**. Das neutrale Konfetti wird angezogen, weil das Lineal in ihm die Ladungen **verschiebt**: Das heißt Influenz (nächster Schritt).

> **Elektrische Ladung:**
> | Begriff | Das Wichtigste |
> | Einheit | Coulomb (C) |
> | Elementarladung | e = 1,6 · 10⁻¹⁹ C; Q = n · e |
> | negativ / positiv | Elektronen zu viel / zu wenig |
> | Ladungserhaltung | nur trennen oder ausgleichen, nie erzeugen |
> | Kräfte | gleichnamig stoßen ab, ungleichnamig ziehen an |

**Beispiel:** Das Lineal trägt −16 nC. Das sind n = 16 · 10⁻⁹ : 1,6 · 10⁻¹⁹ = **10¹¹** Elektronen zu viel, 100 Milliarden, und doch nur ein winziger Bruchteil aller Elektronen im Lineal.

**Türklinke:** Beim Gehen über den Teppich reiben die Sohlen, der Körper lädt sich auf einige tausend Volt auf. An der Klinke gleicht sich die Ladung schlagartig aus: der kleine Schlag.""")

T('Experimentierstation: das Elektroskop', """**Mit einem Elektroskop weist man Ladung nach:** Ein Metallstab mit drehbarem Zeiger. Gleichnamige Ladungen auf Stab und Zeiger stoßen einander ab, der Zeiger schlägt aus.

[[Animation elektroskop]]

**So gehst du vor:** 1. Negativen Stab nähern, ohne zu berühren. 2. Stab wegnehmen. 3. Aufladen: mit dem Stab berühren, dann wegnehmen. 4. Probier, was entlädt: Holzstäbchen oder Metalllöffel? 5. Nochmals laden und Uranerz danebenlegen. Sag jeweils vorher, was passieren wird.

[[Klick]]

> **Influenz:** Ein geladener Körper verschiebt in einem Körper in seiner Nähe die Ladungen. In **Metallen** wandern die freien Elektronen: zur positiven Kugel hin, von der negativen weg. In **Isolatoren** (Papier, Glas, Wasser) verschieben sich die Elektronenhüllen nur ein wenig: Die Atome werden zu **Dipolen**. Weil die ungleichnamige Seite näher ist, überwiegt die Anziehung: **Ein geladener Körper zieht einen neutralen immer an.**

| Beobachtung am Elektroskop | Erklärung |
| Stab genähert, nicht berührt: Ausschlag | Influenz: Elektronen werden in den Zeiger gedrückt; oben bleibt + |
| Stab weg: Ausschlag verschwindet | Ladungen gleichen sich im Metall wieder aus |
| Stab berührt: Ausschlag bleibt | Elektronen sind übergegangen, Elektroskop ist geladen |
| Holzstäbchen: Ausschlag bleibt | Holz ist ein Isolator, nichts fließt ab |
| Metalllöffel in der Hand: Ausschlag weg | Ladung fließt über Löffel und Körper zur Erde |
| Uranerz daneben: Ausschlag sinkt langsam | die Strahlung ionisiert die Luft, sie leitet ein wenig |

**Mit Elektroskopen zum Nobelpreis:** Der Österreicher Victor Franz Hess nahm 1912 Elektroskope im Ballon auf 5 km Höhe mit. Sie entluden sich oben schneller als am Boden: Aus dem Weltall kommt Strahlung, die **kosmische Strahlung**.

Wassermoleküle sind von sich aus Dipole, darum lenkt das Lineal den Wasserstrahl so deutlich ab.""")

A('Übung 1: Ladung und Influenz', ['ph2-es-reiben-luecke', 'ph2-es-lineal', 'ph2-es-elektroskop-mc'])

T('Messstation: Coulombs Gesetz', """**Wie stark ziehen sich zwei Ladungen an?** Coulomb hat es 1785 mit einer Drehwaage gemessen, wie später Cavendish die Gravitation.

[[Animation coulomb]]

**So gehst du vor:** Lass Q₁ und Q₂ gleich und verdopple den Abstand: Was macht die Kraft? Dann verdopple eine Ladung. Trag die Werte ein und vergleiche mit der Kurve unten.

[[Klick]]

> **Coulombsches Gesetz:**
> ~ F = k · Q₁ · Q₂ / r²    mit k = 9 · 10⁹ N · m²/C²
> Doppelter Abstand: ein Viertel der Kraft. Doppelte Ladung: doppelte Kraft. Gleichnamig abstoßend, ungleichnamig anziehend, auf beide Körper gleich groß.

[[Grafik 1]]

**Vergleich mit der Gravitation:** Dieselbe Form, F = G · m₁ · m₂ / r².

| Gravitation | Coulombkraft |
| zwischen Massen | zwischen Ladungen |
| nur anziehend | anziehend oder abstoßend |
| sehr schwach, G winzig | sehr stark, k riesig |
| regiert den Makrokosmos (Planeten) | regiert den Mikrokosmos (Atome, Chemie) |

**Wer gewinnt?** Zwei Elektronen stoßen einander elektrisch ab und ziehen einander durch ihre Masse an. Dividiert man die beiden Kräfte, kürzt sich der Abstand weg: F_C / F_G = k · e² : (G · m²) = **4 · 10⁴²**, egal wie weit sie voneinander entfernt sind. Eine 4 mit 42 Nullen! Deshalb hält die elektrische Kraft Atome und Moleküle zusammen, nicht die Gravitation. Dass wir im Alltag trotzdem vor allem die Gravitation spüren, liegt daran, dass sich positive und negative Ladungen fast überall ausgleichen, Massen aber nicht.""", g_coulomb)

A('Übung 2: Coulombkraft', ['es-coulomb', 'ph2-es-elektronenpaar-tab', 'ph2-es-vergleich-zuord'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Ladung | Q = n · e, e = 1,6 · 10⁻¹⁹ C; Erhaltung; Reibung trennt Elektronen |
> | Influenz | Ladungsverschiebung durch einen geladenen Körper in der Nähe; Neutrales wird angezogen |
> | Elektroskop | Zeiger schlägt bei gleichnamiger Ladung aus; Leiter und ionisierte Luft entladen |
> | Coulomb | F = k · Q₁ · Q₂ / r², k = 9 · 10⁹; wie Gravitation, aber unvorstellbar viel stärker und auch abstoßend |

**Rückblick:** Das Lineal und das Konfetti: Erkläre jetzt mit dem Wort „Influenz“, warum etwas Neutrales angezogen wird.

**Weiter:** Wie „weiß“ das Konfetti, dass das Lineal da ist, ohne es zu berühren? Lernpfad [[Lernpfad: Elektrisches Feld und Kondensator]].""")

A('Selbsttest', ['ph2-es-st-ladung', 'ph2-es-st-luecke', 'ph2-es-st-stellung-mc'])

PF('ladung', 'Ladung, Influenz und Coulombkraft',
   'Lineal und Konfetti: Ladung und Elementarladung, Reibungselektrizität, Elektroskop-Versuche, Influenz, Coulombsches Gesetz an der Messstation, Vergleich mit der Gravitation.',
   'Elektrostatik')
PK('ladung', 'Ladung, Influenz und Coulombkraft', ['ph2-pk-es-elektronen', 'ph2-pk-es-coulomb', 'ph2-pk-es-abstand-tab', 'ph2-pk-es-influenz-mc', 'ph2-pk-es-zuord', 'ph2-pk-es-luecke', 'ph2-pk-es-stellung-mc'], 'Elektrostatik')

# =====================================================================================================================
# ELEKTROSTATIK 2: Elektrisches Feld und Kondensator
# =====================================================================================================================
T('Wie „weiß“ das Konfetti, dass das Lineal da ist?', """**Das geriebene Lineal zieht Konfetti an, ohne es zu berühren.** Was glaubst du: Wie kommt die Kraft durch die Luft?

[[Klick]]

Faradays Idee: Eine Ladung verändert den Raum um sich herum, sie erzeugt ein **elektrisches Feld**. Das Konfetti spürt das Feld an seinem eigenen Ort. Genauso erzeugt die Erde ein Schwerefeld: g = 9,81 N/kg ist die Kraft auf 1 kg.

> **Elektrische Feldstärke:** Kraft auf eine positive Probeladung von 1 C.
> ~ E = F / Q    bzw.    F = Q · E
> Einheit N/C = V/m. E ist ein Vektor und zeigt in Richtung der Kraft auf eine positive Ladung. Feld einer Punktladung: E = k · Q / r².

[[Bild ph-feldbilder]]

> **Feldlinien** zeigen die Kraftrichtung auf eine positive Ladung; sie beginnen bei + und enden bei −; je dichter, desto stärker das Feld; sie schneiden sich nie; auf Metalloberflächen stehen sie senkrecht.

**Feldlinienbild lesen:** Von einer Ladung gehen doppelt so viele Linien aus wie bei der anderen enden? Dann ist sie doppelt so groß. Linien laufen weg: positiv; laufen hin: negativ.

**Homogenes Feld:** Zwischen zwei parallelen, entgegengesetzt geladenen Platten (Plattenkondensator) sind die Feldlinien parallel und gleich dicht: Das Feld ist **überall gleich stark**, die Kraft auf eine Ladung in der Mitte genauso groß wie nahe einer Platte. Bei der Punktladung nimmt es mit 1/r² ab.

**Beispiel:** Ein Staubkorn mit 5 nC im Feld 20 000 V/m: F = Q · E = 5 · 10⁻⁹ · 20 000 = 10⁻⁴ N = **0,1 mN**. Wenig, aber für ein Staubkorn reicht es: So holt ein Elektrofilter den Staub aus dem Rauch.""")

T('Spannung, Arbeit und Elektronvolt', """**Was hat die Spannung aus dem Stromkreis mit dem Feld zu tun?**

[[Klick]]

Eine Masse hochzuheben kostet Arbeit W = m · g · h. Eine positive Ladung gegen das Feld zu verschieben genauso: W = F · s = Q · E · s. Der Teil E · s hängt nur vom Feld und vom Weg ab und heißt **Spannung** U: ein „elektrischer Höhenunterschied“.

> **Spannung und Arbeit:**
> ~ W = Q · U    U = W / Q    1 V = 1 J/C
> Im homogenen Feld (Plattenabstand d):
> ~ U = E · d    E = U / d
> Flächen ohne Spannung untereinander (senkrecht zu den Feldlinien) heißen **Äquipotentialflächen**, wie Höhenschichtlinien im Gebirge.

**Beispiel:** d = 2 cm, 1000 V: E = 50 000 V/m; 2 µC von − nach + bringen: W = 2 · 10⁻⁶ · 1000 = 2 mJ.

> **Elektronvolt:** Energie, die ein Elektron (oder Proton) beim Durchlaufen von 1 V gewinnt:
> ~ 1 eV = 1,6 · 10⁻¹⁹ J
> Die Einheit der Atom-, Kern- und Teilchenphysik: Lichtteilchen 2 eV, Röntgen 50 keV, Kernbindung MeV, LHC TeV.

**Ionentriebwerk einer Raumsonde:** Ein Xenon-Ion (m = 2,2 · 10⁻²⁵ kg, eine Elementarladung) startet in Ruhe und durchläuft 1000 V. Dann hat es E_kin = 1000 eV = 1,6 · 10⁻¹⁶ J, und aus E_kin = m · v² / 2 folgt v = √(2 · E_kin / m) = √(2 · 1,6 · 10⁻¹⁶ : 2,2 · 10⁻²⁵) ≈ **38 km/s**, rund zehnmal so schnell wie das Gas einer normalen Rakete. Leichtere Teilchen werden bei gleicher Spannung viel schneller.

**Das Feld der Erde:** Bei Schönwetter etwa 130 V/m zwischen Boden (−) und Atmosphäre (+). Zwischen Kopf und Füßen liegen 200 V, die man nicht spürt, weil der Körper leitet und alles auf Bodenpotenzial zieht.""")

T('Messstation: der Millikan-Versuch', """**Wie misst man die Ladung eines einzelnen Elektrons?** Millikan (1909) ließ winzige Öltröpfchen zwischen zwei Platten schweben.

[[Animation millikan]]

**So gehst du vor:** Stell die Spannung so ein, dass das Tröpfchen schwebt. Trag ein. Dann „Neues Tröpfchen“ und wieder. Vergleiche die Ladungen: Was fällt auf?

[[Klick]]

> **Millikan-Versuch:** Schwebt das Tröpfchen, ist die elektrische Kraft gleich der Gewichtskraft:
> ~ Q · E = m · g    Q · U / d = m · g    Q = m · g · d / U
> Alle gemessenen Ladungen sind **ganzzahlige Vielfache von 1,6 · 10⁻¹⁹ C**: Die Ladung ist gequantelt, die Elementarladung ist gemessen (Nobelpreis 1923).

**Beispiel:** m = 2,0 · 10⁻¹⁵ kg, d = 5 mm, schwebt bei U = 204 V: Q = 2 · 10⁻¹⁵ · 9,81 · 0,005 : 204 = 4,8 · 10⁻¹⁹ C = **3 e**. Das Tröpfchen hat drei Elektronen zu viel. (Die Masse bestimmte Millikan aus der Sinkgeschwindigkeit ohne Feld.)""")

A('Übung 1: Feld, Spannung, Millikan', ['ph2-es-filter-tab', 'ph2-es-ionen', 'ph2-es-millikan-mc'])

T('Kondensator, Käfig und Blitzableiter', """**Warum bricht das Telefonat im Lift ab, und warum soll man bei Gewitter im Freien die Füße zusammenstellen?**

[[Klick]]

> **Kondensator:** zwei leitende Flächen, getrennt durch einen Isolator; speichert Ladung, Q = C · U. Die **Kapazität** C (Einheit Farad) ist größer bei größerer Plattenfläche, kleinerem Abstand und mit Isolator (Dielektrikum) dazwischen.

Anwendungen: Blitzgerät und Defibrillator (langsam laden, in Millisekunden abgeben), Glätten in Netzteilen, Zeitschaltungen, Tastaturen und Touchscreen (der Finger wird zur zweiten Platte).

> **Faradayscher Käfig:** Ein geschlossenes Metallgehäuse (auch ein Gitter) schirmt elektrische Felder ab: Influenz verschiebt die Elektronen so lange, bis das Feld im Inneren null ist. Beispiele: Liftkabine, Gitter in der Mikrowellentür, Alufolie um die Bankomatkarte. Ein Auto schützt bei Gewitter auf dieselbe Weise.

[[Bild ph-spitze]]

> **Spitzenwirkung:** Feldlinien stehen senkrecht auf Metall; an Spitzen drängen sie sich zusammen, dort ist das Feld am stärksten. Wird es stark genug, wird die Luft dort leitend und leuchtet manchmal sogar: Seeleute kannten dieses **Elmsfeuer** an den Mastspitzen als Gewitterwarnung. Am Hausdach nutzt man die Spitze mit einer dicken Erdleitung als Blitzableiter.

**Schrittspannung:** Schlägt ein Blitz in den Boden, fließt der Strom nach allen Seiten weg, die Spannung im Boden nimmt nach außen ab. Zwischen gespreizten Füßen liegt dann eine Spannung, zwischen eng zusammenstehenden fast keine. Deshalb: **Hocke, Füße zusammen, nicht hinlegen.** Kühe mit vier weit auseinanderstehenden Beinen trifft es öfter.

**Stellung nehmen:** Ein Freund will bei Gewitter unter dem einzelnen hohen Baum am Feld warten. Zwei Gründe dagegen? (Spitzenwirkung, Schrittspannung neben dem Stamm.)""")

A('Übung 2: Anwendungen', ['es-kondensator', 'ph2-es-alufolie-mc', 'ph2-es-elmsfeuer-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Feldstärke | E = F / Q in N/C = V/m; Feldlinien von + nach −, dicht = stark |
> | homogenes Feld | Plattenkondensator: überall gleich; E = U / d |
> | Spannung | U = W / Q, „elektrischer Höhenunterschied“; Äquipotentialflächen |
> | Elektronvolt | 1 eV = 1,6 · 10⁻¹⁹ J; v = √(2 E_kin / m) |
> | Millikan | Q · U / d = m · g; Ladung gequantelt, e = 1,6 · 10⁻¹⁹ C |
> | Kondensator | Q = C · U; C wächst mit A, 1/d, Dielektrikum |
> | Käfig, Spitze | Metallhülle feldfrei; Feld an Spitzen stark: Blitzableiter |

**Rückblick:** Wie „weiß“ das Konfetti, dass das Lineal da ist? Antworte mit dem Wort „Feld“.""")

A('Selbsttest', ['ph2-es-st-feld', 'ph2-es-st-luecke2', 'ph2-es-st-stellung2-mc'])

PF('feld', 'Elektrisches Feld und Kondensator',
   'Feldbegriff und Feldlinien, homogenes Feld, Spannung und Arbeit, Elektronvolt, Millikan-Versuch an der Messstation, Kondensator, Faraday-Käfig, Elmsfeuer und Schrittspannung.',
   'Elektrostatik')
PK('feld', 'Elektrisches Feld und Kondensator', ['es-feldlinien', 'ph2-pk-es-feldstaerke', 'ph2-pk-es-platten-tab', 'ph2-pk-es-proton', 'ph2-pk-es-kondensator-mc', 'ph2-pk-es-klick', 'ph2-pk-es-stellung2-mc'], 'Elektrostatik')

PFADE, PAKETE = B.PFADE, B.PAKETE
