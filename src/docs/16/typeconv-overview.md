---
title: "10.1. Aperçu"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="typeconv.html">Conversion de types</a></span> » <span class="breadcrumb-node">Aperçu</span><div class="supported-versions">Supported Versions: <a href="../18/typeconv-overview.html">18</a> / <a href="../17/typeconv-overview.html">17</a> / <strong>16</strong> / <a href="../15/typeconv-overview.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="typeconv.html" title="Chapitre 10. Conversion de types"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 10. Conversion de types</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="typeconv.html" title="Chapitre 10. Conversion de types"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/typeconv-overview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="typeconv-oper.html" title="10.2. Opérateurs">10.2. Opérateurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 10\.1\. Aperçu { id="TYPECONV-OVERVIEW" }

<div class="pgContent"><p>
   <acronym class="acronym">SQL</acronym> est un langage fortement typé. C'est-à-dire que chaque
   élément de données est associé à un type de données qui détermine son
   comportement et son utilisation permise. <span class="productname">PostgreSQL</span>
   a un système de types extensible qui est beaucoup plus général et flexible que
   les autres implémentations de <acronym class="acronym">SQL</acronym>.  Par conséquent, la
   plupart des comportements de conversion de types dans
   <span class="productname">PostgreSQL</span> sont régis par des règles générales plutôt
   que par une heuristique <span class="foreignphrase"><em class="foreignphrase">ad hoc</em></span>. Cela permet aux
   expressions de types mixtes d'être significatives, même avec des types définis
   par l'utilisateur.
  </p><p>
   L'analyseur de <span class="productname">PostgreSQL</span> divise les éléments
   lexicaux en cinq catégories fondamentales :
   les entiers, les nombres non entiers, les chaînes de caractères, les
   identifiants et
   les mots-clés.  Les constantes de la plupart des types non numériques
   sont d'abord classifiées comme chaînes de caractères. La définition du
   langage <acronym class="acronym">SQL</acronym> permet de spécifier le nom des types
   avec une chaîne et ce mécanisme peut être utilisé dans
   <span class="productname">PostgreSQL</span> pour lancer l'analyseur sur le
   bon chemin. Par exemple, la requête :

   </p><pre class="screen">SELECT text 'Origin' AS "label", point '(0,0)' AS "value";

 label  | value
--------+-------
 Origin | (0,0)
(1 row)</pre><p>

a deux constantes littérales, de types <code class="type">text</code> et
<code class="type">point</code>. Si un type n'est pas spécifié pour une chaîne
littérale, alors le type <code class="type">unknown</code> est assigné
initialement pour être résolu dans les étapes ultérieures comme décrit
plus bas.
</p><p>
Il y a quatre constructions <acronym class="acronym">SQL</acronym> fondamentales
qui exigent des règles distinctes de conversion de types dans l'analyseur
de <span class="productname">PostgreSQL</span> :

</p><div class="variablelist"><dl class="variablelist"><dt><span class="term">
Les appels de fonctions
</span></dt><dd><p>
Une grande partie du système de types de
<span class="productname">PostgreSQL</span> est construite autour d'un riche
ensemble de fonctions.  Les fonctions peuvent avoir un ou
plusieurs arguments. Puisque
<span class="productname">PostgreSQL</span> permet la surcharge des
fonctions, le nom seul de la fonction n'identifie pas de manière unique la
fonction à appeler ; l'analyseur doit sélectionner la bonne fonction
par rapport aux types des arguments fournis.
</p></dd><dt><span class="term">
Les opérateurs
</span></dt><dd><p>
<span class="productname">PostgreSQL</span> autorise les expressions avec
des opérateurs de préfixe (un argument) aussi bien
qu'infixes (deux arguments). Comme les fonctions, les opérateurs peuvent être
surchargés. Du coup, le même problème existe pour sélectionner le bon opérateur.
</p></dd><dt><span class="term">
Le stockage des valeurs
</span></dt><dd><p>
Les instructions <acronym class="acronym">SQL</acronym> <code class="command">INSERT</code> et
<code class="command">UPDATE</code> placent le résultat des expressions dans
une table. Les expressions dans une instruction doivent être en accord avec
le type des colonnes cibles et peuvent être converties vers celles-ci.
</p></dd><dt><span class="term">
Les constructions <code class="literal">UNION</code>, <code class="literal">CASE</code> et des
constructions relatives
</span></dt><dd><p>
Comme toutes les requêtes issues d'une instruction
<code class="command">SELECT</code> utilisant une union doivent apparaître dans
un ensemble unique de colonnes, les types de résultats de chaque
instruction <code class="command">SELECT</code> doivent être assortis et convertis en un
ensemble uniforme.  De façon similaire, les expressions de résultats d'une
construction <code class="literal">CASE</code> doivent être converties vers un type commun
de façon à ce que l'ensemble de l'expression <code class="literal">CASE</code> ait un
type de sortie connu. Quelques autres constructions, telles que
<code class="literal">ARRAY[]</code> et les fonctions <code class="function">GREATEST</code>
et <code class="function">LEAST</code>, nécessitent de la même façon la détermination
d'un type commun aux différentes sous-expressions.
</p></dd></dl></div><p>
</p><p>
Les catalogues systèmes stockent les informations concernant l'existence de
conversions entre certains types de données et la façon
d'exécuter ces conversions.  Les conversions sont appelées
<em class="firstterm">casts</em> en anglais. Des conversions de types
supplémentaires peuvent être ajoutées par l'utilisateur avec la commande
<a class="xref" href="sql-createcast.html" title="CREATE CAST"><span class="refentrytitle">CREATE CAST</span></a> (c'est
habituellement réalisé en
conjonction avec la définition de nouveaux types de données.
L'ensemble des conversions entre les types prédéfinis a été
soigneusement choisi et le mieux est de ne pas le modifier).
</p><a id="id-1.5.9.6.6" class="indexterm"></a><p>
Une heuristique supplémentaire est fournie dans l'analyseur pour permettre de
meilleures estimations sur la bonne conversion de type parmi un groupe de types
qui ont des conversions implicites. Les types de données sont divisés en
plusieurs <em class="firstterm">catégories de type</em> basiques, incluant
<code class="type">boolean</code>, <code class="type">numeric</code>, <code class="type">string</code>,
<code class="type">bitstring</code>, <code class="type">datetime</code>, <code class="type">timespan</code>,
<code class="type">geometric</code>, <code class="type">network</code> et définis par l'utilisateur.
(Pour une liste, voir <a class="xref" href="catalog-pg-type.html#CATALOG-TYPCATEGORY-TABLE" title="Tableau 53.65. Codes typcategory">Tableau 53.65</a> ; mais
notez qu'il est aussi possible de créer des catégories de type personnalisées.)
À l'intérieur de chaque catégorie, il peut y avoir un ou plusieurs
<em class="firstterm">types préférés</em>, qui sont sélectionnés quand il y a un
choix possible de types. Avec une sélection attentive des types
préférés et des conversions implicites disponibles, il est possible de s'assurer
que les expressions ambiguës (celles avec plusieurs solutions candidates) peuvent
être résolues d'une façon utile.
</p><p>
Toutes les règles de conversion de types sont écrites en gardant à l'esprit
plusieurs principes :

</p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
Les conversions implicites ne doivent jamais avoir de résultats
surprenants ou imprévisibles.
</p></li><li class="listitem"><p>
Il n'y aura pas de surcharge depuis l'analyseur ou l'exécuteur si une
requête n'a pas besoin d'une conversion implicite de types.  C'est-à-dire que
si une requête est bien formulée et si les types sont déjà bien distinguables,
alors la requête devra s'exécuter sans perte de temps supplémentaire et sans
introduire à l'intérieur de celle-ci des appels à des conversions
implicites non nécessaires.
</p></li><li class="listitem"><p>
De plus, si une requête nécessite habituellement une conversion
implicite pour une fonction et si l'utilisateur définit une nouvelle
fonction avec les types des arguments corrects, l'analyseur devrait
utiliser cette nouvelle fonction et ne fera plus de conversions
implicites en utilisant l'ancienne fonction.
</p></li></ul></div><p>
</p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="typeconv.html" title="Chapitre 10. Conversion de types"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 10. Conversion de types</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="typeconv.html" title="Chapitre 10. Conversion de types"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/typeconv-overview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="typeconv-oper.html" title="10.2. Opérateurs">10.2. Opérateurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/typeconv-overview.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/typeconv.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
