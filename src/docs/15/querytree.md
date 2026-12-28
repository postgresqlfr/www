---
title: "41.1. Arbre de requêtes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="rules.html">Système de règles</a></span> » <span class="breadcrumb-node">Arbre de requêtes</span><div class="supported-versions">Supported Versions: <a href="../18/querytree.html">18</a> / <a href="../17/querytree.html">17</a> / <a href="../16/querytree.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="rules.html" title="Chapitre 41. Système de règles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 41. Système de règles</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="rules.html" title="Chapitre 41. Système de règles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/querytree.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="rules-views.html" title="41.2. Vues et système de règles">41.2. Vues et système de règles <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 41\.1\. Arbre de requêtes { id="QUERYTREE" }

<div class="pgContent"><a id="id-1.8.6.6.2" class="indexterm"></a><p>
   Pour comprendre comment fonctionne le système de règles, il est nécessaire
   de comprendre quand il est appelé et quelles sont ses entrées et sorties.
  </p><p>
   Le système de règles est situé entre l'analyseur et le planificateur. Il
   prend la sortie de l'analyseur, un arbre de requête et les règles de
   réécriture définies par l'utilisateur qui sont aussi des arbres de requêtes
   avec quelques informations supplémentaires, et crée zéro ou plusieurs arbres
   de requêtes comme résultat. Donc, son entrée et sortie sont toujours des
   éléments que l'analyseur lui-même pourrait avoir produit et, du coup, tout
   ce qu'il voit est représentable basiquement comme une instruction
   <acronym class="acronym">SQL</acronym>.
  </p><p>
   Maintenant, qu'est-ce qu'un arbre de requêtes ? C'est une
   représentation interne d'une instruction <acronym class="acronym">SQL</acronym> où les
   parties qui le forment sont stockées séparément. Ces arbres de requêtes sont
   affichables dans le journal de traces du serveur si vous avez configuré les
   paramètres <code class="varname">debug_print_parse</code>,
   <code class="varname">debug_print_rewritten</code>, ou
   <code class="varname">debug_print_plan</code>. Les actions de règles sont aussi
   enregistrées comme arbres de requêtes dans le catalogue système
   <code class="structname">pg_rewrite</code>. Elles ne sont pas formatées comme la
   sortie de traces mais elles contiennent exactement la même information.
  </p><p>
   Lire un arbre de requête brut requiert un peu d'expérience. Mais comme les
   représentations <acronym class="acronym">SQL</acronym> des arbres de requêtes sont
   suffisantes pour comprendre le système de règles, ce chapitre ne
   vous apprendra pas à les lire.
  </p><p>
   Lors de la lecture des représentations <acronym class="acronym">SQL</acronym> des arbres de
   requêtes dans ce chapitre, il est nécessaire d'être capable d'identifier les
   morceaux cassés de l'instruction lorsqu'ils sont dans la structure de l'arbre
   de requête. Les parties d'un arbre de requêtes sont

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">
      le type de commande
     </span></dt><dd><p>
       C'est une simple valeur indiquant quelle commande
       (<code class="command">select</code>, <code class="command">insert</code>,
       <code class="command">update</code>, <code class="command">delete</code>)
       l'arbre de requêtes produira.
      </p></dd><dt><span class="term">
      la table d'échelles
      <a id="id-1.8.6.6.7.2.2.1.1" class="indexterm"></a>
     </span></dt><dd><p>
       La table d'échelles est une liste des relations utilisées dans la
       requête. Dans une instruction <code class="command">select</code>, ce sont les
       relations données après le mot clé <code class="literal">from</code>.
      </p><p>
       Chaque entrée de la table d'échelles identifie une table ou une vue et
       indique par quel nom elle est désignée dans les autres parties de la
       requête. Dans l'arbre de requêtes, les entrées de la table d'échelles
       sont référencées par des numéros plutôt que par des noms. Il
       importe donc peu, ici, de savoir s'il y a des noms dupliqués comme cela
       peut être le cas avec une instruction <acronym class="acronym">SQL</acronym>. Cela peut
       arriver après l'assemblage des tables d'échelle des règles.
       Les exemples de ce chapitre ne sont pas confrontés à cette situation.
      </p></dd><dt><span class="term">
      la relation résultat
     </span></dt><dd><p>
       C'est un index dans la table d'échelles qui identifie la relation où
       iront les résultats de la requête.
      </p><p>
       Les requêtes <code class="command">select</code> n'ont pas de
       relation résultat. Le cas spécial d'un <code class="command">select into</code>
       est pratiquement identique à un <code class="command">create table</code> suivi
       par un <code class="literal">insert ... select</code> et n'est pas discuté
       séparément ici.
      </p><p>
       Pour les commandes <code class="command">insert</code>, <code class="command">update</code>
       et <code class="command">delete</code>, la relation de résultat est la table (ou
       vue !) où les changements prennent effet.
      </p></dd><dt><span class="term">
      la liste cible
      <a id="id-1.8.6.6.7.2.4.1.1" class="indexterm"></a>
     </span></dt><dd><p>
       La liste cible est une liste d'expressions définissant le résultat
       d'une requête. Dans le cas d'un <code class="command">select</code>, ces
       expressions sont celles qui construisent la sortie finale de la requête.
       Ils correspondent aux expressions entre les mots clés
       <code class="command">select</code> et <code class="command">from</code>
       (<code class="literal">*</code> est seulement une abréviation pour tous les noms
       de colonnes d'une relation. Il est étendu par l'analyseur en colonnes
       individuelles, pour que le système de règles ne le voie jamais).
      </p><p>
       Les commandes <code class="command">delete</code> n'ont pas besoin d'une liste
       normale de
       colonnes car elles ne produisent aucun résultat. En fait, l'optimiseur
       ajoutera une entrée spéciale <acronym class="acronym">ctid</acronym> pour aller
       jusqu'à la liste de cibles vide pour permettre à l'exécuteur de trouver
       la ligne à supprimer. (<acronym class="acronym">CTID</acronym> est ajouté quand la
       relation résultante est une table ordinaire. S'il s'agit d'une vue,
       une variable de type ligne est ajoutée à la place, par le système de
       règles, comme décrit dans
       <a class="xref" href="rules-views.html#RULES-VIEWS-UPDATE" title="41.2.4. Mise à jour d'une vue">Section 41.2.4</a>.)
      </p><p>
       Pour les commandes <code class="command">insert</code>, la liste cible décrite les
       nouvelles lignes devant aller dans la relation résultat. Elle consiste
       en des expressions de la clause <code class="literal">values</code> ou en celles de la
       clause <code class="command">select</code> dans <code class="literal">insert ...
        SELECT</code>. La première étape du processus de réécriture ajoute
       les entrées de la liste cible pour les colonnes n'ont affecté par la
       commande originale mais ayant des valeurs par défaut. Toute colonne
       restante (avec soit une valeur donnée soit une valeur par défaut) sera
       remplie par le planificateur avec une expression NULL constante.
      </p><p>
       Pour les commandes <code class="command">update</code>, la liste cible décrite les
       nouvelles lignes remplaçant les anciennes. Dans le système des règles,
       elle contient seulement les expressions de la partie <code class="literal">set
        colonne = expression</code> de la commande. Le planificateur gèrera
       les colonnes manquantes en insérant des expressions qui copient les
       valeurs provenant de l'ancienne ligne dans la nouvelle. Comme pour
       <code class="command">DELETE</code>, un <acronym class="acronym">CTID</acronym> ou une variable
       de type ligne est ajouté pour que l'exécuteur puisse identifier
       l'ancienne ligne à mettre à jour.
      </p><p>
       Chaque entrée de la liste cible contient une expression qui peut être
       une valeur constante, une variable pointant vers une colonne d'une des
       relations de la table d'échelles, un paramètre ou un arbre d'expressions
       réalisé à partir d'appels de fonctions, de constantes, de variables,
       d'opérateurs, etc.
      </p></dd><dt><span class="term">
      la qualification
     </span></dt><dd><p>
       La qualification de la requête est une expression ressemblant à une de
       celles contenues dans les entrées de la liste cible. La valeur résultant
       de cette expression est un booléen indiquant si l'opération
       (<code class="command">insert</code>, <code class="command">update</code>,
       <code class="command">delete</code> ou <code class="command">select</code>) pour la ligne de
       résultat final devrait être exécutée ou non. Elle correspond à la clause
       <code class="literal">where</code> d'une instruction <acronym class="acronym">SQL</acronym>.
      </p></dd><dt><span class="term">
      l'arbre de jointure
     </span></dt><dd><p>
       L'arbre de jointure de la requête affiche la structure de la clause
       <code class="literal">from</code>. Pour une simple requête comme <code class="literal">select ... from
        a, b, c</code>, l'arbre de jointure est une simple liste d'éléments
       de <code class="literal">from</code> parce que nous sommes autorisés à les joindre dans
       tout ordre. Mais quand des expressions <code class="literal">join</code>, et plus
       particulièrement les jointures externes, sont utilisées, nous devons les
       joindre dans l'ordre affiché par les jointures. Dans ce cas, l'arbre de
       jointure affiche la structure des expressions <code class="literal">join</code>. Les
       restrictions associées avec ces clauses <code class="literal">join</code> particulières
       (à partir d'expressions <code class="literal">on</code> ou <code class="literal">using</code>) sont
       enregistrées comme des expressions de qualification attachées aux
       nœuds
       de l'arbre de jointure. Il s'avère agréable d'enregistrer l'expression
       de haut niveau <code class="literal">where</code> comme une qualification attachée à
       l'élément de l'arbre de jointure de haut niveau. Donc, réellement,
       l'arbre de jointure représente à la fois les clauses <code class="literal">from</code> et
       <code class="literal">where</code> d'un <code class="command">select</code>.
      </p></dd><dt><span class="term">
      le reste
     </span></dt><dd><p>
       Les autres parties de l'arbre de requête comme la clause <code class="literal">order
        BY</code> n'ont pas d'intérêt ici. Le système de règles substitue quelques
       entrées lors de l'application des règles mais ceci n'a pas grand-chose à
       voir avec les fondamentaux du système de règles.
      </p></dd></dl></div><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="rules.html" title="Chapitre 41. Système de règles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 41. Système de règles</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="rules.html" title="Chapitre 41. Système de règles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/querytree.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="rules-views.html" title="41.2. Vues et système de règles">41.2. Vues et système de règles <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/querytree.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/rules.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
