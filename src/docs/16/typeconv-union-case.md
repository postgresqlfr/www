---
title: "10.5. Constructions UNION, CASE et constructions relatives"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="typeconv.html">Conversion de types</a></span> » <span class="breadcrumb-node">Constructions <code class="literal">UNION</code>, <code class="literal">CASE</code> et
constructions relatives</span><div class="supported-versions">Supported Versions: <a href="../18/typeconv-union-case.html">18</a> / <a href="../17/typeconv-union-case.html">17</a> / <strong>16</strong> / <a href="../15/typeconv-union-case.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="typeconv-query.html" title="10.4. Stockage de valeurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 10.4. Stockage de valeurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="typeconv.html" title="Chapitre 10. Conversion de types"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/typeconv-union-case.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="typeconv-select.html" title="10.6. Colonnes de sortie du SELECT">10.6. Colonnes de sortie du SELECT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 10\.5\. Constructions <code class="literal">UNION</code>, <code class="literal">CASE</code> et constructions relatives { id="TYPECONV-UNION-CASE" }

<div class="pgContent"><a id="id-1.5.9.10.2" class="indexterm"></a><a id="id-1.5.9.10.3" class="indexterm"></a><a id="id-1.5.9.10.4" class="indexterm"></a><a id="id-1.5.9.10.5" class="indexterm"></a><a id="id-1.5.9.10.6" class="indexterm"></a><a id="id-1.5.9.10.7" class="indexterm"></a><p>
Les constructions SQL avec des <code class="literal">UNION</code> doivent
potentiellement faire correspondre des types différents pour avoir un
ensemble unique dans le résultat.  L'algorithme de résolution est
appliqué séparément à chaque colonne de sortie d'une requête d'union.
Les constructions <code class="literal">INTERSECT</code> et <code class="literal">EXCEPT</code> résolvent
des types différents de la même manière qu'<code class="literal">UNION</code>. Quelques
autres constructions <code class="literal">CASE</code>, <code class="literal">ARRAY</code>,
<code class="function">VALUES</code>, et les fonctions <code class="function">GREATEST</code> et
<code class="function">LEAST</code> utilisent le même
algorithme pour faire correspondre les expressions qui les composent et
sélectionner un type de résultat.
</p><div class="procedure" id="id-1.5.9.10.9"><p class="title"><strong>Résolution des types pour <code class="literal">UNION</code>,
<code class="literal">CASE</code> et les constructions relatives</strong></p><ol class="procedure" type="1"><li class="step"><p>
Si toutes les entrées sont du même type et qu'il ne s'agit pas du type
<code class="type">unknown</code>, résoudre comme étant de ce type.
</p></li><li class="step"><p>
Si un type en entrée est un domaine, le traiter comme le type de base du domaine
pour toutes les étapes suivantes.
  <a href="#ftn.id-1.5.9.10.9.3.1.1" class="footnote"><sup class="footnote" id="id-1.5.9.10.9.3.1.1">[12]</sup></a>
</p></li><li class="step"><p>
Si toutes les entrées sont du type <code class="type">unknown</code>, résoudre comme
étant du type <code class="type">text</code> (le type préféré de la catégorie
chaîne).  Dans le cas contraire, les entrées
<code class="type">unknown</code> seront ignorées pour les règles restantes.
</p></li><li class="step"><p>
Si toutes les entrées non inconnues ne sont pas toutes de la même
catégorie, échouer.
</p></li><li class="step"><p>
Sélectionne le premier type en entrée connu comme le type candidat, puis
considère chaque autre type en entrée connu, de gauche à droite.
  <a href="#ftn.id-1.5.9.10.9.6.1.1" class="footnote"><sup class="footnote" id="id-1.5.9.10.9.6.1.1">[13]</sup></a>
Si le type candidat peut être converti implicitement dans l'autre type, mais
pas vice versa, sélectionne l'autre type comme nouveau type candidat. Puis
continue en considérant les entrées restantes. Si, à tout moment de ce
traitement, un type préféré est sélectionné, s'arrête de considérer les
entrées supplémentaires.
</p></li><li class="step"><p>
Convertir toutes les entrées vers le type candidat final. Échoue s'il n'y a
pas de conversion implicite à partir de l'entrée donnée vers le type candidat.
</p></li></ol></div><p>
Quelques exemples suivent.
</p><div class="example" id="id-1.5.9.10.11"><p class="title"><strong>Exemple 10.10. Résolution de types avec des types sous-spécifiés dans une union</strong></p><div class="example-contents"><p>
</p><pre class="screen">SELECT text 'a' AS "text" UNION SELECT 'b';

 text
------
 a
 b
(2 rows)</pre><p>
Ici, la chaîne de type inconnu <code class="literal">'b'</code> sera convertie
vers le type <code class="type">text</code>.
</p></div></div><br class="example-break" /><div class="example" id="id-1.5.9.10.12"><p class="title"><strong>Exemple 10.11. Résolution de types dans une union simple</strong></p><div class="example-contents"><p>
</p><pre class="screen">SELECT 1.2 AS "numeric" UNION SELECT 1;

 numeric
---------
       1
     1.2
(2 rows)</pre><p>
Le littéral <code class="literal">1.2</code> est du type <code class="type">numeric</code> et la valeur
<code class="literal">1</code>, de type <code class="type">integer</code>, peut
être convertie implicitement vers un type <code class="type">numeric</code>, donc ce
type est utilisé.
</p></div></div><br class="example-break" /><div class="example" id="id-1.5.9.10.13"><p class="title"><strong>Exemple 10.12. Résolution de types dans une union transposée</strong></p><div class="example-contents"><p>
</p><pre class="screen">SELECT 1 AS "real" UNION SELECT CAST('2.2' AS REAL);

 real
------
    1
  2.2
(2 rows)</pre><p>
Dans cet exemple, le type <code class="type">real</code> (réel) ne peut pas être
implicitement converti en <code class="type">integer</code> (entier), mais un
<code class="type">integer</code> peut être implicitement converti en <code class="type">real</code> ; le
résultat de l'union est résolu comme étant un <code class="type">real</code>.
</p></div></div><br class="example-break" /><div class="example" id="id-1.5.9.10.14"><p class="title"><strong>Exemple 10.13. Résolution de type dans une union imbriquée</strong></p><div class="example-contents"><p>
</p><pre class="screen">
SELECT NULL UNION SELECT NULL UNION SELECT 1;

ERROR:  UNION types text and integer cannot be matched
 </pre><p>
 Cet échec survient parce que <span class="productname">PostgreSQL</span> traite
 plusieurs <code class="literal">UNION</code> comme une imbrication d'opérations sous
 forme de paires ; c'est-à-dire que cette entrée est identique à
 </p><pre class="screen">
(SELECT NULL UNION SELECT NULL) UNION SELECT 1;
 </pre><p>
 Le <code class="literal">UNION</code> interne est résolu en émettant le type
 <code class="type">text</code>, suivant les règles données ci-dessus. Puis le
 <code class="literal">UNION</code> externe a en entrée les types <code class="type">text</code> et
 <code class="type">integer</code>, amenant l'erreur observée. Le problème peut être corrigé
 en s'assurant que le <code class="literal">UNION</code> le plus à gauche dispose au
 moins d'une entrée du type résultant désiré.
</p><p>
 Les opérations <code class="literal">INTERSECT</code> et <code class="literal">EXCEPT</code>
 procèdent de la même façon. Néanmoins, les autres constructions décrites dans
 cette section considèrent toutes leurs entrées en une seule étape de
 résolution.
</p></div></div><br class="example-break" /><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.5.9.10.9.3.1.1" class="footnote"><p><a href="#id-1.5.9.10.9.3.1.1" class="para"><sup class="para">[12] </sup></a>
    Un peu comme le traitement des arguments de type domaine pour les opérateurs
    et les fonctions, ce comportement permet à un type domaine d'être préservé par
    un <code class="literal"> UNION </code> ou toute construction similaire, tant que
    l'utilisateur veille à ce que toutes les entrées soient explicitement ou
    implicitement du type exact. Dans le cas contraire, le type de base du
    domaine sera utilisé.
   </p></div><div id="ftn.id-1.5.9.10.9.6.1.1" class="footnote"><p><a href="#id-1.5.9.10.9.6.1.1" class="para"><sup class="para">[13] </sup></a>
    Pour des raisons historiques, <code class="literal">CASE</code> traite sa clause
    <code class="literal">ELSE</code> (s'il y en a) comme la <span class="quote">« <span class="quote">première</span> »</span>
    entrée, et les clauses <code class="literal">THEN</code> sont considérés après ça.
    Dans tous les autres cas, <span class="quote">« <span class="quote">de gauche à droite</span> »</span> signifie
    l'ordre dans lequel les expressions apparaissent dans le texte de la
    requête.
   </p></div></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="typeconv-query.html" title="10.4. Stockage de valeurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 10.4. Stockage de valeurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="typeconv.html" title="Chapitre 10. Conversion de types"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/typeconv-union-case.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="typeconv-select.html" title="10.6. Colonnes de sortie du SELECT">10.6. Colonnes de sortie du SELECT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/typeconv-union-case.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/typeconv.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
