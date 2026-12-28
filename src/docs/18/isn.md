---
title: "F.20. isn -- types de données pour les nombres du standard international (ISBN, EAN, UPC, etc.)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">isn  --  types de données pour les nombres du standard international
  (ISBN, EAN, UPC, etc.)</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/isn.html">17</a> / <a href="../16/isn.html">16</a> / <a href="../15/isn.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="intarray.html" title="F.19. intarray  --  manipuler des tableaux d&#x27;entiers"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.19. intarray  --  manipuler des tableaux d&#x27;entiers</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/isn.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="lo.html" title="F.21. lo  --  gérer les Large Objects">F.21. lo  --  gérer les Large Objects <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.20\. isn \-\- types de données pour les nombres du standard international (ISBN, EAN, UPC, etc\.) { id="ISN" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="isn.html#ISN-DATA-TYPES">F.20.1. Types de données</a></span></dt><dt><span class="sect2"><a href="isn.html#ISN-CASTS">F.20.2. Conversions</a></span></dt><dt><span class="sect2"><a href="isn.html#ISN-FUNCS-OPS">F.20.3. Fonctions et opérateurs</a></span></dt><dt><span class="sect2"><a href="isn.html#ISN-CONFIGURATION-PARAMETERS">F.20.4. Paramètres de configuration</a></span></dt><dt><span class="sect2"><a href="isn.html#ISN-EXAMPLES">F.20.5. Exemples</a></span></dt><dt><span class="sect2"><a href="isn.html#ISN-BIBLIOGRAPHY">F.20.6. Bibliographie</a></span></dt><dt><span class="sect2"><a href="isn.html#ISN-AUTHOR">F.20.7. Auteur</a></span></dt></dl></div><a id="id-1.11.7.31.2" class="indexterm"></a><p>
  Le module <code class="filename">isn</code> fournit des types de données pour les
  standards internationaux de numérotation suivants : EAN13, UPC, ISBN
  (livres), ISMN (musique) et ISSN (numéro de série). Les nombres sont validés
  en saisie suivant une liste de préfixes codés en dur ; cette liste de
  préfixes est aussi utilisée pour placer un trait d'union sur les nombres en
  sortie. Comme de nouveaux préfixes sont ajoutés de temps en temps, la liste
  des préfixes pourrait devenir obsolète. Il est probable qu'une prochaine
  version de ce module utilisera une liste stockée sous la forme d'une ou
  plusieurs tables qui pourront être modifiées aisément par les utilisateurs
  quand cela se révélera nécessaire. Néanmoins, actuellement, la liste est
  modifiable uniquement par changement du code source et recompilation. Il est
  aussi possible que la validation du préfixe et le support des traits d'union
  soient supprimés de ce module dans une version future.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p></div>

### F\.20\.1\. Types de données { id="ISN-DATA-TYPES" }

<div class="pgContent"><p>
   <a class="xref" href="isn.html#ISN-DATATYPES" title="Tableau F.10. Types de données isn">Tableau F.10</a> affiche les types de données fournis par le
   module <code class="filename">isn</code>.
  </p><div class="table" id="ISN-DATATYPES"><p class="title"><strong>Tableau F.10. Types de données <code class="filename">isn</code></strong></p><div class="table-contents"><table class="table" summary="Types de données isn" border="1"><colgroup><col class="col1" /><col class="col2" /></colgroup><thead><tr><th>Type de données</th><th>Description</th></tr></thead><tbody><tr><td><code class="type">EAN13</code></td><td>
       Numéro d'article européen (<span class="foreignphrase"><em class="foreignphrase">European Article
        Numbers</em></span>), toujours affiché dans le format de l'EAN13
      </td></tr><tr><td><code class="type">ISBN13</code></td><td>
       Numéro standard international pour les livres
       (<span class="foreignphrase"><em class="foreignphrase">International Standard Book Numbers</em></span>) à
       afficher dans le nouveau format EAN13
      </td></tr><tr><td><code class="type">ISMN13</code></td><td>
       Numéro standard international pour la musique
       (<span class="foreignphrase"><em class="foreignphrase">International Standard Music Numbers</em></span>) à
       afficher dans le nouveau format EAN13
      </td></tr><tr><td><code class="type">ISSN13</code></td><td>
       Numéro de série au standard international (<span class="foreignphrase"><em class="foreignphrase">International
        Standard Serial Numbers</em></span>) à afficher dans le nouveau
       format EAN13
      </td></tr><tr><td><code class="type">ISBN</code></td><td>
       Numéro standard international pour les livres
       (<span class="foreignphrase"><em class="foreignphrase">International Standard Book Numbers</em></span>) à
       afficher dans l'ancien format court
      </td></tr><tr><td><code class="type">ISMN</code></td><td>
       Numéro standard international pour la musique
       (<span class="foreignphrase"><em class="foreignphrase">International Standard Music Numbers</em></span>) à
       afficher dans l'ancien format court
      </td></tr><tr><td><code class="type">ISSN</code></td><td>
       Numéro de série au standard international (<span class="foreignphrase"><em class="foreignphrase">International
        Standard Serial Numbers</em></span>) à afficher dans l'ancien
       format court
      </td></tr><tr><td><code class="type">UPC</code></td><td>
       Code produit universel (<span class="foreignphrase"><em class="foreignphrase">Universal Product
        Codes</em></span>)
      </td></tr></tbody></table></div></div><br class="table-break" /><p>
   Quelques notes :
  </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>Les nombres ISBN13, ISMN13, ISSN13 sont tous des nombres EAN13.</p></li><li class="listitem"><p>Les nombres EAN13 ne sont pas toujours des ISBN13, ISMN13 ou ISSN13
     (mais certains le sont).</p></li><li class="listitem"><p>Certains nombres ISBN13 peuvent être affichés comme des ISBN.</p></li><li class="listitem"><p>Certains nombres ISMN13 peuvent être affichés comme des ISMN.</p></li><li class="listitem"><p>Certains nombres ISSN13 peuvent être affichés comme des ISSN.</p></li><li class="listitem"><p>Les nombres UPC sont un sous-ensemble des nombres EAN13 (ce sont
     basiquement des EAN13 sans le premier <code class="literal">0</code>).</p></li><li class="listitem"><p>Tous les nombres UPC, ISBN, ISMN et ISSN numbers peuvent être
     représentés sous la forme EAN13.</p></li></ol></div><p>
   En interne, tous ces types utilisent la même représentation (un entier sur
   64 bits), et tous sont interchangeables. Plusieurs types sont fournis pour
   contrôler le formatage de l'affichage et pour permettre une vérification
   très fine de la validité des entrées qui est supposée dénoter un type
   particulier de nombre.
  </p><p>
   Les types <code class="type">ISBN</code>, <code class="type">ISMN</code> et <code class="type">ISSN</code>
   afficheront la version courte du nombre (ISxN 10) quand c'est possible, et
   afficheront la version au format ISxN 13 pour les nombres qui ne tiennent
   pas dans la version courte. Les types <code class="type">EAN13</code>,
   <code class="type">ISBN13</code>, <code class="type">ISMN13</code> et <code class="type">ISSN13</code> afficheront
   toujours la version longue de l'ISxN (EAN13).
  </p></div>

### F\.20\.2\. Conversions { id="ISN-CASTS" }

<div class="pgContent"><p>
   Le module <code class="filename">isn</code> fournit les paires suivantes pour les
   conversions de types :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     ISBN13 &lt;=&gt; EAN13
    </p></li><li class="listitem"><p>
     ISMN13 &lt;=&gt; EAN13
    </p></li><li class="listitem"><p>
     ISSN13 &lt;=&gt; EAN13
    </p></li><li class="listitem"><p>
     ISBN &lt;=&gt; EAN13
    </p></li><li class="listitem"><p>
     ISMN &lt;=&gt; EAN13
    </p></li><li class="listitem"><p>
     ISSN &lt;=&gt; EAN13
    </p></li><li class="listitem"><p>
     UPC  &lt;=&gt; EAN13
    </p></li><li class="listitem"><p>
     ISBN &lt;=&gt; ISBN13
    </p></li><li class="listitem"><p>
     ISMN &lt;=&gt; ISMN13
    </p></li><li class="listitem"><p>
     ISSN &lt;=&gt; ISSN13
    </p></li></ul></div><p>
   Lors d'une conversion d'<code class="type">EAN13</code> vers un autre type, il y a une
   vérification à l'exécution que la valeur est dans le domaine de l'autre
   type et une erreur est renvoyée dans le cas contraire. Les autres
   conversions sont simplement un renommage qui succèdera à chaque fois.
  </p></div>

### F\.20\.3\. Fonctions et opérateurs { id="ISN-FUNCS-OPS" }

<div class="pgContent"><p>
   Le module <code class="filename">isn</code> fournit des opérateurs de comparaison
   standard, plus un support des index B-Tree et hachés pour tous les types de
   données. De plus, il existe plusieurs fonctions spécialisées, listées dans
   <a class="xref" href="isn.html#ISN-FUNCTIONS" title="Tableau F.11. Fonctions de isn">Tableau F.11</a>. Dans cette table, <code class="type">isn</code>
   signifie un des types de données de ce module :
  </p><div class="table" id="ISN-FUNCTIONS"><p class="title"><strong>Tableau F.11. Fonctions de <code class="filename">isn</code></strong></p><div class="table-contents"><table class="table" summary="Fonctions de isn" border="1"><colgroup><col /></colgroup><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.31.7.3.2.1.1.1.1.1" class="indexterm"></a>
        <code class="function">make_valid</code> ( <code class="type">isn</code> )
        → <code class="returnvalue">isn</code>
       </p>
       <p>
        Efface le drapeau invalid-check-digit de la valeur.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.31.7.3.2.1.2.1.1.1" class="indexterm"></a>
        <code class="function">is_valid</code> ( <code class="type">isn</code> )
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Vérifie la présence du drapeau invalid-check-digit.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.31.7.3.2.1.3.1.1.1" class="indexterm"></a>
        <code class="function">isn_weak</code> ( <code class="type">boolean</code> )
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Met en place le mode fiable, et renvoie la nouvelle configuration.
        Cette fonction est conservée pour la compatibilité ascendante. La
        façon recommandée pour configurer le mode fiable est via le
        paramètre de configuration <code class="varname">isn.weak</code>.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">isn_weak</code> ()
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Renvoie le statut actuel du mode fiable.
        Cette fonction est conservée pour la compatibilité ascendante. La
        façon recommandée pour configurer le mode fiable est via le
        paramètre de configuration <code class="varname">isn.weak</code>.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

### F\.20\.4\. Paramètres de configuration { id="ISN-CONFIGURATION-PARAMETERS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="ISN-CONFIGURATION-PARAMETERS-WEAK"><span class="term">
     <code class="varname">isn.weak</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.31.8.2.1.1.3" class="indexterm"></a>
    </span> <a href="#ISN-CONFIGURATION-PARAMETERS-WEAK" class="id_link">#</a></dt><dd><p>
      <code class="varname">isn.weak</code> active le mode de saisie faible, qui permet
      d'accepter des valeurs en entrée ISN même si le chiffre de vérification
      est faux. La valeur par défaut est <code class="literal">false</code>, qui rejette
      les chiffres de vérification invalides.
      digits.
     </p></dd></dl></div><p>
   Pourquoi voudriez-vous utiliser le mode faible ? Tout simplement parce
   que vous pouvez avoir une grosse collection de nombres ISBN, et que
   beaucoup d'entre eux, quelque soit la raison, ont un mauvais chiffre de
   vérification (peut-être que les nombres ont été scannés à partir d'une
   liste imprimée et que l'OCR s'est trompé sur les numéros, peut-être que les
   numéros ont été saisis manuellement... qui sait). Bref, le fait est que
   vous pouvez vouloir corriger ça, mais que vous voulez être capable d'avoir
   tous les nombres dans votre base de données pour que vous puissiez vérifier
   l'information et peut-être utiliser un outil externe pour localiser les
   nombres invalides dans la base de données, puis les vérifier et valider
   plus facilement ; donc par exemple, vous voudrez sélectionner tous les
   nombres invalides dans la table.
  </p><p>
   Quand vous insérez des nombres invalides dans une table en utilisant le
   mode faible, le nombre sera inséré avec le chiffre de vérification corrigé,
   mais il sera affiché avec un point d'exclamation (<code class="literal">!</code>) à
   la fin, par exemple <code class="literal">0-11-000322-5!</code>. Ce marqueur
   d'invalidité peut être vérifié avec la fonction
   <code class="function">is_valid</code> et effacé avec la fonction
   <code class="function">make_valid</code>.
  </p><p>
   Vous pouvez aussi forcer l'insertion de nombres marquées comme invalides,
   même quand vous n'êtes pas dans le mode faible, en ajoutant le caractère
   <code class="literal">!</code> à la fin du nombre.
  </p><p>
   Une autre fonctionnalité spéciale est que, durant la saisie, vous pouvez
   écrire <code class="literal">?</code> à la place du chiffre de vérification. Ce
   dernier sera calculé et inséré automatiquement.
  </p></div>

### F\.20\.5\. Exemples { id="ISN-EXAMPLES" }

```sql
--Using the types directly:
SELECT isbn('978-0-393-04002-9');
SELECT isbn13('0901690546');
SELECT issn('1436-4522');

--Casting types:
-- note that you can only cast from ean13 to another type when the
-- number would be valid in the realm of the target type;
-- thus, the following will NOT work: select isbn(ean13('0220356483481'));
-- but these will:
SELECT upc(ean13('0220356483481'));
SELECT ean13(upc('220356483481'));

--Create a table with a single column to hold ISBN numbers:
CREATE TABLE test (id isbn);
INSERT INTO test VALUES('9780393040029');

--Automatically calculate check digits (observe the '?'):
INSERT INTO test VALUES('220500896?');
INSERT INTO test VALUES('978055215372?');

SELECT issn('3251231?');
SELECT ismn('979047213542?');

--Using the weak mode:
SET isn.weak TO true;
INSERT INTO test VALUES('978-0-11-000533-4');
INSERT INTO test VALUES('9780141219307');
INSERT INTO test VALUES('2-205-00876-X');
SET isn.weak TO false;

SELECT id FROM test WHERE NOT is_valid(id);
UPDATE test SET id = make_valid(id) WHERE id = '2-205-00876-X!';

SELECT * FROM test;

SELECT isbn13(id) FROM test;
  
```

### F\.20\.6\. Bibliographie { id="ISN-BIBLIOGRAPHY" }

<div class="pgContent"><p>
   Les informations qui ont permis l'implémentation de ce module ont été
   récupérées sur plusieurs sites, dont :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p><a class="ulink" href="https://www.isbn-international.org/" target="_top">https://www.isbn-international.org/</a></p></li><li class="listitem"><p><a class="ulink" href="https://www.issn.org/" target="_top">https://www.issn.org/</a></p></li><li class="listitem"><p><a class="ulink" href="https://www.ismn-international.org/" target="_top">https://www.ismn-international.org/</a></p></li><li class="listitem"><p><a class="ulink" href="https://www.wikipedia.org/" target="_top">https://www.wikipedia.org/</a></p></li></ul></div><p>
   Les préfixes utilisées pour le formatage ont été récupérés à partir
   de :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p><a class="ulink" href="https://www.gs1.org/standards/id-keys" target="_top">https://www.gs1.org/standards/id-keys</a></p></li><li class="listitem"><p><a class="ulink" href="https://en.wikipedia.org/wiki/List_of_ISBN_registration_groups" target="_top">https://en.wikipedia.org/wiki/List_of_ISBN_registration_groups</a></p></li><li class="listitem"><p><a class="ulink" href="https://www.isbn-international.org/content/isbn-users-manual/29" target="_top">https://www.isbn-international.org/content/isbn-users-manual/29</a></p></li><li class="listitem"><p><a class="ulink" href="https://en.wikipedia.org/wiki/International_Standard_Music_Number" target="_top">https://en.wikipedia.org/wiki/International_Standard_Music_Number</a></p></li><li class="listitem"><p><a class="ulink" href="https://www.ismn-international.org/ranges/tools" target="_top">https://www.ismn-international.org/ranges/tools</a></p></li></ul></div><p>
   Nous avons porté une grande attention lors de la création des algorithmes
   et ils ont été vérifiés méticuleusement par rapport aux algorithmes
   suggérés dans les manuels utilisateurs officiels ISBN, ISMN et ISSN.
  </p></div>

### F\.20\.7\. Auteur { id="ISN-AUTHOR" }

<div class="pgContent"><p>
   Germán Méndez Bravo (Kronuz), 2004–2006
  </p><p>
   Ce module est inspiré du code <code class="filename">isbn_issn</code> de Garrett A.
   Wollman.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="intarray.html" title="F.19. intarray  --  manipuler des tableaux d&#x27;entiers"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.19. intarray  --  manipuler des tableaux d&#x27;entiers</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/isn.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="lo.html" title="F.21. lo  --  gérer les Large Objects">F.21. lo  --  gérer les Large Objects <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/isn.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/isn.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
