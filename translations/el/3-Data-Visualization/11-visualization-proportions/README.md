# Οπτικοποίηση αναλογιών

|![ Σκίtchnote by [(@sketchthedoτσα)](https://sketchthedocs.dev) ](../../../../translated_images/el/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Οπτικοποίηση αναλογιών - _Σκίτσο από τον/την [@nitya](https://twitter.com/nitya)_ |

Σε αυτό το μάθημα θα οπτικοποιήσετε **αναλογίες**: τις μετρήσεις κατηγοριών διαιρεμένες με τον συνολικό αριθμό παρατηρήσεων. Το σύνολο δεδομένων μανιταριών Agaricus/Lepiota περιέχει 8.124 υποθετικά δείγματα με 23 στήλες. Ο αριθμός των γραμμών δεν αντιστοιχεί σε πλήθος διακριτών ειδών ούτε αποτελεί εκτίμηση της αφθονίας τους στη φύση.

Αυτά τα δείγματα προορίζονται για την εκμάθηση ανάλυσης δεδομένων, όχι για να αποφασίσετε αν ένα πραγματικό μανιτάρι είναι ασφαλές για κατανάλωση. Θα συγκρίνετε τρεις τρόπους απεικόνισης των μερών ενός συνόλου:

- Κυκλικά διαγράμματα 🥧
- Διαγράμματα ντόνατ 🍩
- Διαγράμματα waffle 🧇

> 💡 Χρησιμοποιήστε τα παραδείγματα Matplotlib και PyWaffle σε αυτό το μάθημα για να εξερευνήσετε το σύνολο δεδομένων μανιταριών. Το [αποθετήριο Charticulator](https://github.com/microsoft/charticulator) έχει αρχειοθετηθεί· τα παλαιότερα σεμινάριά του δεν αποτελούν απαιτούμενη ή συντηρούμενη μαθησιακή διαδρομή.

## [Κουίζ πριν από το μάθημα](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Γνωρίστε τα μανιτάρια σας 🍄

Τα μανιτάρια είναι πολύ ενδιαφέροντα. Ας εισαγάγουμε ένα σύνολο δεδομένων για να το μελετήσουμε:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Εμφανίζεται ένας πίνακας με μερικά εξαιρετικά δεδομένα για ανάλυση:


| κλάση     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Οι στήλες περιγράφουν κατηγορίες με κείμενο. Για να σχεδιάσετε αναλογίες, μετρήστε τις γραμμές σε κάθε κατηγορία· δεν χρειάζεται να αντιστοιχίσετε αυθαίρετους αριθμούς στα ονόματα των κατηγοριών. Στο εκπαιδευτικό περιβάλλον του μαθήματος με pandas 2.3, αυτές οι στήλες κειμένου χρησιμοποιούν τον τύπο `object` dtype (τύπο δεδομένων):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Το αποτέλεσμα είναι:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Οι νεότερες εκδόσεις του pandas ενδέχεται να συναγάγουν έναν ειδικό τύπο δεδομένων συμβολοσειράς, οπότε η παραπάνω λίστα μπορεί να διαφέρει. Η ακόλουθη προαιρετική μετατροπή αλλάζει τις στήλες κειμένου που εντοπίστηκαν στον τύπο `category` dtype του pandas· τα βήματα καταμέτρησης λειτουργούν τόσο με στήλες κειμένου όσο και με κατηγορικές στήλες.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` είναι μια νέα σύνοψη ομαδοποιημένη κατά κλάση βρώσιμων και/δηλητηριωδών μανιταριών· οι αρχικές γραμμές στο `mushrooms` παραμένουν διαθέσιμες. `count()` μετρά τις μη κενές καταχωρίσεις σε κάθε στήλη. Εδώ οι μετρήσεις αυτές συμφωνούν, επειδή οι στήλες που χρησιμοποιούνται για αυτά τα διαγράμματα δεν έχουν κενές καταχωρίσεις.


| Κλάση | Πλήθος δειγμάτων | Ποσοστό επί των 8.124 δειγμάτων |
| --- | ---: | ---: |
| Βρώσιμα | 4,208 | 51.8% |
| Δηλητηριώδη | 3,916 | 48.2% |

Αυτός ο συνοπτικός πίνακας παρουσιάζει τις μετρήσεις που χρησιμοποιούνται παρακάτω. Η στήλη προέλευσης `population` περιέχει ετικέτες κατηγοριών όπως «Scattered»· η στήλη `edibleclass['population']` περιέχει το **πλήθος των μη κενών καταχωρίσεων**, και όχι έναν μετρημένο πληθυσμό μανιταριών.

Αν ακολουθήσετε τη σειρά που παρουσιάζεται σε αυτόν τον πίνακα για να δημιουργήσετε τις ετικέτες κατηγοριών, μπορείτε να φτιάξετε ένα κυκλικό διάγραμμα:

## Κυκλικά διαγράμματα!

Ένα **κυκλικό διάγραμμα** χωρίζει έναν κύκλο σε τμήματα ανάλογα με τις μετρήσεις. Χρησιμοποιήστε κατηγορίες που είναι αμοιβαία αποκλειόμενες και μαζί αποτελούν το σύνολο που αναφέρεται. Διατηρήστε έναν πίνακα μετρήσεων δίπλα στο διάγραμμα, ώστε οι αναγνώστες να μη χρειάζεται να εκτιμούν τις τιμές από τις γωνίες των τμημάτων.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Ορίστε, ένα κυκλικό διάγραμμα που δείχνει τις αναλογίες των δεδομένων αυτών, σύμφωνα με αυτές τις δύο κλάσεις μανιταριών. Είναι πολύ σημαντικό να είναι σωστή η σειρά των ετικετών, ιδίως εδώ, γι’ αυτό φροντίστε να επαληθεύσετε τη σειρά με την οποία δημιουργείται ο πίνακας ετικετών!

![κυκλικό διάγραμμα](../../../../translated_images/el/pie1-wb.e201f2fcc3354131.webp)

## Ντόνατ!

Ένα κάπως πιο ενδιαφέρον οπτικά κυκλικό διάγραμμα είναι το διάγραμμα ντόνατ, δηλαδή ένα κυκλικό διάγραμμα με μια τρύπα στο κέντρο. Ας εξετάσουμε τα δεδομένα μας με αυτή τη μέθοδο.

Ρίξτε μια ματιά στους διάφορους βιότοπους όπου φυτρώνουν μανιτάρια:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Εδώ, ομαδοποιείτε τα δεδομένα σας ανά βιότοπο. Υπάρχουν 7 καταχωρισμένοι, επομένως χρησιμοποιήστε τους ως ετικέτες για το διάγραμμα ντόνατ:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![διάγραμμα ντόνατ](../../../../translated_images/el/donut-wb.be3c12a22712302b.webp)

Αυτός ο κώδικας προσθέτει έναν λευκό κύκλο πάνω από το κέντρο του κυκλικού διαγράμματος. Αλλάξτε το `0.40` για να προσαρμόσετε την ακτίνα της τρύπας, όχι τις υποκείμενες αναλογίες. Για επτά κατηγορίες, ένα οριζόντιο ραβδόγραμμα με ετικέτες συχνά διευκολύνει τη σύγκριση σε σχέση με τα τμήματα.

Τα διαγράμματα ντόνατ μπορούν να τροποποιηθούν με διάφορους τρόπους για να αλλάξουν οι ετικέτες. Ειδικότερα, οι ετικέτες μπορούν να επισημανθούν για ευκολότερη ανάγνωση. Μάθετε περισσότερα στην [τεκμηρίωση](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Τώρα που μάθατε πώς να ομαδοποιείτε τα δεδομένα σας και να τα παρουσιάζετε ως κυκλικό διάγραμμα ή ντόνατ, μπορείτε να εξερευνήσετε και άλλους τύπους διαγραμμάτων. Δοκιμάστε ένα διάγραμμα waffle, που είναι απλώς ένας διαφορετικός τρόπος διερεύνησης ποσοτήτων.

## Διαγράμματα waffle!

Ένα διάγραμμα «waffle» απεικονίζει αναλογίες ως πλέγμα τετραγώνων. Χρησιμοποιήστε το [PyWaffle](https://pywaffle.readthedocs.io/) από το [κοινόχρηστο περιβάλλον του μαθήματος](../../INSTALLATION.md)· προετοιμάστε το πριν ανοίξετε το notebook, αντί να εγκαθιστάτε πακέτα μέσα στα κελιά ανάλυσης.

Επιλέξτε ένα τμήμα των δεδομένων σας για ομαδοποίηση:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Δημιουργήστε ένα διάγραμμα waffle φτιάχνοντας ετικέτες και έπειτα ομαδοποιώντας τα δεδομένα σας:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Καθένα από τα 1.000 πλακίδια αντιπροσωπεύει περίπου το 0,1% των παρατηρήσεων. Η στρογγυλοποίηση προς τα κάτω των ακριβών ποσοστώσεων και η απόδοση των πλακιδίων που απομένουν στις μεγαλύτερες δεκαδικές διαφορές διατηρεί το σύνολο ακριβώς στα 1.000· κάθε κατηγορία διαφέρει από το ακριβές ποσοστό της κατά λιγότερο από ένα πλακίδιο. Οι ετικέτες και τα χρώματα ακολουθούν τον ίδιο δείκτη κατηγορίας, οπότε δεν μπορούν να αποσυντονιστούν χωρίς να γίνει αντιληπτό. Αυτά τα υποθετικά δείγματα προορίζονται για ανάλυση και ποτέ για καθοδήγηση σχετικά με το αν ένα μανιτάρι είναι βρώσιμο.

![διάγραμμα waffle](../../../../translated_images/el/waffle.5455dbae4ccf17d5.webp)

✅ Το PyWaffle υποστηρίζει επίσης εικονίδια από τους ενσωματωμένους πόρους Font Awesome· τα διαθέσιμα εικονίδια εξαρτώνται από την εγκατεστημένη έκδοση. Αν δοκιμάσετε εικονίδια, διατηρήστε το μέγεθός τους σταθερό και δώστε τις μετρήσεις ή τα ποσοστά ως κείμενο, αντί να βασίζεστε μόνο στο χρώμα.

Εξασκηθήκατε σε τρεις τρόπους απεικόνισης των μερών ενός συνόλου. Πριν επιλέξετε έναν, βεβαιωθείτε ότι οι κατηγορίες δεν επικαλύπτονται και ότι οι μετρήσεις τους αθροίζονται στο αναφερόμενο σύνολο. Διατηρήστε διαθέσιμες τις ακριβείς μετρήσεις και χρησιμοποιήστε ραβδόγραμμα όταν οι ακριβείς συγκρίσεις είναι σημαντικότερες από την απεικόνιση μερών προς το σύνολο.

## 🚀 Πρόκληση

Χρησιμοποιήστε το Matplotlib για να συγκρίνετε τις μετρήσεις των ίδιων κατηγοριών σε ένα κυκλικό διάγραμμα και σε ένα ραβδόγραμμα. Διατηρήστε σταθερές τις ετικέτες κατηγοριών και τα χρώματα και εξηγήστε ποιο διάγραμμα διευκολύνει περισσότερο τη σύγκριση μικρών διαφορών.

## [Κουίζ μετά το μάθημα](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Επανάληψη και αυτομελέτη

Μερικές φορές δεν είναι προφανές πότε πρέπει να χρησιμοποιήσετε κυκλικό διάγραμμα, διάγραμμα ντόνατ ή διάγραμμα waffle. Ακολουθούν μερικά άρθρα για να διαβάσετε σχετικά με αυτό το θέμα:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Κάντε έρευνα για να βρείτε περισσότερες πληροφορίες σχετικά με αυτή τη δύσκολη επιλογή.

## Εργασία

[Δοκιμάστε το στο Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->