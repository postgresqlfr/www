---
title: "FETCH"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">FETCH</span><div class="supported-versions">Supported Versions: <a href="../18/sql-fetch.html">18</a> / <strong>17</strong> / <a href="../16/sql-fetch.html">16</a> / <a href="../15/sql-fetch.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-explain.html" title="EXPLAIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> EXPLAIN</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-fetch.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-grant.html" title="GRANT">GRANT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-FETCH"></a><div class="titlepage"></div><a id="id-1.9.3.149.1" class="indexterm"></a><a id="id-1.9.3.149.2" class="indexterm"></a></div>

## <span class="refentrytitle">FETCH</span>

<div class="pgContent"><p>FETCH — Récupérer les lignes d'une requête à l'aide d'un curseur</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">FETCH [ <em class="replaceable"><code>direction</code></em> ] [ FROM | IN ] <em class="replaceable"><code>nom_curseur</code></em>

<span class="phrase">où <em class="replaceable"><code>direction</code></em> fait partie
de :</span>

    NEXT
    PRIOR
    FIRST
    LAST
    ABSOLUTE <em class="replaceable"><code>nombre</code></em>
    RELATIVE <em class="replaceable"><code>nombre</code></em>
    <em class="replaceable"><code>nombre</code></em>
    ALL
    FORWARD
    FORWARD <em class="replaceable"><code>nombre</code></em>
    FORWARD ALL
    BACKWARD
    BACKWARD <em class="replaceable"><code>nombre</code></em>
    BACKWARD ALL
  </pre></div>

## Description { id="id-1.9.3.149.6" }

<div class="pgContent"><p>
   <code class="command">FETCH</code> récupère des lignes en utilisant un curseur précédemment
   ouvert.
  </p><p>
   À un curseur est associée une position associée utilisée par <code class="command">FETCH</code>.
   Le curseur peut être positionné avant la première ligne du résultat de la
   requête, sur une ligne particulière du résultat ou après la dernière ligne du
   résultat. À sa création, le curseur est positionné avant la première ligne.
   Après récupération de lignes, le curseur est positionné sur la ligne la plus
   récemment récupérée. Si <code class="command">FETCH</code> atteint la fin des lignes
   disponibles, il est positionné après la dernière
   ligne ou avant la première ligne dans le cas d'une récupération remontante.
   <code class="command">FETCH ALL</code> ou <code class="command">FETCH BACKWARD ALL</code> positionne toujours le
   curseur après la dernière ligne ou avant la première ligne.
  </p><p>
   Les formes <code class="literal">NEXT</code>, <code class="literal">PRIOR</code>, <code class="literal">FIRST</code>,
   <code class="literal">LAST</code>, <code class="literal">ABSOLUTE</code>, <code class="literal">RELATIVE</code> récupèrent une
   seule ligne après déplacement approprié du curseur. Si cette ligne
   n'existe pas, un résultat vide est renvoyé et le curseur est positionné
   avant la première ligne ou après la dernière ligne, en fonction du sens de
   la progression.
  </p><p>
   Les formes utilisant <code class="literal">FORWARD</code> et <code class="literal">BACKWARD</code> récupèrent
   le nombre de lignes indiqué en se déplaçant en avant ou en arrière, laissant
   le curseur positionné sur la dernière ligne renvoyée (ou après/avant toutes
   les lignes si <em class="replaceable"><code>nombre</code></em> dépasse le
   nombre de lignes disponibles).
  </p><p>
   <code class="literal">RELATIVE 0</code>, <code class="literal">FORWARD 0</code> et
   <code class="literal">BACKWARD 0</code> récupèrent tous la ligne actuelle sans
   déplacer le curseur, c'est-à-dire qu'ils effectuent une nouvelle récupération de la ligne
   dernièrement récupérée. La commande réussit sauf si le curseur est positionné
   avant la première ligne ou après la dernière ligne ; dans ce cas, aucune
   ligne n'est renvoyée.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Cette page décrit l'utilisation des curseurs au niveau de la commande SQL.
    Si vous voulez utiliser des curseurs dans une fonction
    <span class="application">PL/pgSQL</span>, les règles sont différentes  -- 
    voir <a class="xref" href="plpgsql-cursors.html#PLPGSQL-CURSOR-USING" title="41.7.3. Utilisation des curseurs">Section 41.7.3</a>.
   </p></div></div>

## Paramètres { id="id-1.9.3.149.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>direction</code></em></span></dt><dd><p>
      La direction et le nombre de lignes à récupérer. Ce paramètre
      peut prendre les valeurs suivantes :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">NEXT</code></span></dt><dd><p>
          La ligne suivante est récupérée. C'est le comportement par défaut si
          <em class="replaceable"><code>direction</code></em> est omis.
         </p></dd><dt><span class="term"><code class="literal">PRIOR</code></span></dt><dd><p>
          La ligne précédente est récupérée.
         </p></dd><dt><span class="term"><code class="literal">FIRST</code></span></dt><dd><p>
          La première ligne de la requête est récupérée. C'est identique à
          <code class="literal">ABSOLUTE 1</code>.
         </p></dd><dt><span class="term"><code class="literal">LAST</code></span></dt><dd><p>
          La dernière ligne de la requête est récupérée. C'est identique à
          <code class="literal">ABSOLUTE -1</code>.
         </p></dd><dt><span class="term"><code class="literal">ABSOLUTE <em class="replaceable"><code>nombre</code></em></code></span></dt><dd><p>
          La <em class="replaceable"><code>nombre</code></em>-ième ligne de la requête est récupérée, ou la
          <code class="literal">abs(<em class="replaceable"><code>nombre</code></em>)</code>-ième ligne à partir
          de la fin si <em class="replaceable"><code>nombre</code></em> est négatif.
          Le curseur est positionné avant
          la première ligne ou après la dernière si <em class="replaceable"><code>nombre</code></em> est en dehors des
          bornes ; en particulier, <code class="literal">ABSOLUTE 0</code> le
          positionne avant la première ligne.
         </p></dd><dt><span class="term"><code class="literal">RELATIVE <em class="replaceable"><code>nombre</code></em></code></span></dt><dd><p>
          La <em class="replaceable"><code>nombre</code></em>-ième ligne suivante est récupérée, ou la
          <code class="literal">abs(<em class="replaceable"><code>nombre</code></em>)</code>-ième ligne précédente
          si <em class="replaceable"><code>nombre</code></em> est négatif.
          <code class="literal">RELATIVE 0</code> récupère de nouveau la ligne courante, si elle existe.
         </p></dd><dt><span class="term"><em class="replaceable"><code>nombre</code></em></span></dt><dd><p>
          Les <em class="replaceable"><code>nombre</code></em> lignes suivantes sont récupérées.
          C'est identique à <code class="literal">FORWARD <em class="replaceable"><code>nombre</code></em></code>.
         </p></dd><dt><span class="term"><code class="literal">ALL</code></span></dt><dd><p>
          Toutes les lignes restantes sont récupérées. C'est identique à <code class="literal">FORWARD ALL</code>).
         </p></dd><dt><span class="term"><code class="literal">FORWARD</code></span></dt><dd><p>
          La ligne suivante est récupérée. C'est identique à <code class="literal">NEXT</code>.
         </p></dd><dt><span class="term"><code class="literal">FORWARD <em class="replaceable"><code>nombre</code></em></code></span></dt><dd><p>
          Les <em class="replaceable"><code>nombre</code></em> lignes suivantes sont récupérées.
          <code class="literal">FORWARD 0</code> récupère de nouveau la ligne courante.
         </p></dd><dt><span class="term"><code class="literal">FORWARD ALL</code></span></dt><dd><p>
          Toutes les lignes restantes sont récupérées.
         </p></dd><dt><span class="term"><code class="literal">BACKWARD</code></span></dt><dd><p>
          La ligne précédente est récupérée. C'est identique à <code class="literal">PRIOR</code>.
         </p></dd><dt><span class="term"><code class="literal">BACKWARD <em class="replaceable"><code>nombre</code></em></code></span></dt><dd><p>
          Les <em class="replaceable"><code>nombre</code></em> lignes précédentes sont récupérées
          (parcours inverse). <code class="literal">BACKWARD 0</code> récupère de nouveau la ligne
          courante.
         </p></dd><dt><span class="term"><code class="literal">BACKWARD ALL</code></span></dt><dd><p>
          Toutes les lignes précédentes sont récupérées (parcours inverse).
         </p></dd></dl></div><p>
     </p></dd><dt><span class="term"><em class="replaceable"><code>nombre</code></em></span></dt><dd><p>
      Constante de type entier éventuellement signé, qui précise l'emplacement ou le nombre
      de lignes à récupérer. Dans le cas de <code class="literal">FORWARD</code> et
      <code class="literal">BACKWARD</code>, préciser une valeur négative pour
      <em class="replaceable"><code>nombre</code></em> est équivalent à modifier le sens
      de <code class="literal">FORWARD</code> et <code class="literal">BACKWARD</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_curseur</code></em></span></dt><dd><p>
      Le nom d'un curseur ouvert.
     </p></dd></dl></div></div>

## Sorties { id="id-1.9.3.149.8" }

<div class="pgContent"><p>
   En cas de succès, une commande <code class="command">FETCH</code> renvoie une balise de
   commande de la forme
   </p><pre class="screen">FETCH <em class="replaceable"><code>nombre</code></em>
   </pre><p>
   Le <em class="replaceable"><code>nombre</code></em> est le nombre de
   lignes récupérées (éventuellement zéro). Dans
   <span class="application">psql</span>, la balise de commande n'est pas
   réellement affichée car <span class="application">psql</span> affiche à la place
   les lignes récupérées.
  </p></div>

## Notes { id="id-1.9.3.149.9" }

<div class="pgContent"><p>
   Le curseur doit être déclaré avec l'option <code class="literal">SCROLL</code> si
   les variantes de <code class="command">FETCH</code> autres que
   <code class="command">FETCH NEXT</code> ou <code class="command">FETCH FORWARD</code> avec un nombre positif
   sont utilisées.
   Pour les requêtes simples, <span class="productname">PostgreSQL</span> autorise
   les parcours inverses à partir de curseurs non déclarés avec
   <code class="literal">SCROLL</code>. il est toutefois préférable de ne pas se fonder
   sur ce comportement. Si le curseur
   est déclaré avec <code class="literal">NO SCROLL</code>, aucun parcours inverse n'est
   autorisé.
  </p><p>
   Les récupérations <code class="literal">ABSOLUTE</code> ne sont pas plus rapides que
   la navigation vers la ligne désirée par déplacement relatif : de toute
   façon, l'implantation sous-jacente doit parcourir toutes les lignes
   intermédiaires. Les récupérations absolues négatives font même pis :
   la requête doit être lue jusqu'à la fin pour trouver la dernière ligne, puis relue
   en sens inverse à partir de là. Néanmoins, remonter vers le début de la requête
   (comme avec <code class="literal">FETCH ABSOLUTE 0</code>) est rapide.
  </p><p>
   <a class="link" href="sql-declare.html" title="DECLARE"><code class="command">DECLARE</code></a> est utilisé pour
   définir un curseur. <a class="link" href="sql-move.html" title="MOVE"><code class="command">MOVE</code></a>
   est utilisé pour modifier la position du curseur sans récupérer les données.
  </p></div>

## Exemples { id="id-1.9.3.149.10" }

<div class="pgContent"><p>
   Parcourir une table à l'aide d'un curseur :

   </p></div>

```sql
BEGIN WORK;

-- Initialiser le curseur :
DECLARE liahona SCROLL CURSOR FOR SELECT * FROM films;

-- Récupèrer les 5 premières lignes du curseur liahona :
FETCH FORWARD 5 FROM liahona;

 code  |          titre          | did | date_prod  |   genre  |  longueur
-------+-------------------------+-----+------------+----------+-----------
 BL101 | The Third Man           | 101 | 1949-12-23 | Drama    | 01:44
 BL102 | The African Queen       | 101 | 1951-08-11 | Romantic | 01:43
 JL201 | Une Femme est une Femme | 102 | 1961-03-12 | Romantic | 01:25
 P_301 | Vertigo                 | 103 | 1958-11-14 | Action   | 02:08
 P_302 | Becket                  | 103 | 1964-02-03 | Drama    | 02:28

-- Récupèrer la ligne précédente :
FETCH PRIOR FROM liahona;

 code  |  titre  | did | date_prod  |  genre |  longueur
-------+---------+-----+------------+--------+-----------
 P_301 | Vertigo | 103 | 1958-11-14 | Action | 02:08

-- Fermer le curseur et terminer la transaction:
CLOSE liahona;
COMMIT WORK;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.149.11" }

<div class="pgContent"><p>
   Le standard SQL ne définit <code class="command">FETCH</code> que pour une utilisation
   en SQL embarqué. La variante de <code class="command">FETCH</code>
   décrite ici renvoie les données comme s'il s'agissait du
   résultat d'un <code class="command">SELECT</code> plutôt que de le placer dans des variables
   hôtes. À part cela, <code class="command">FETCH</code> est totalement
   compatible avec le standard SQL.
  </p><p>
   Les formes de <code class="command">FETCH</code> qui impliquent <code class="literal">FORWARD</code> et
   <code class="literal">BACKWARD</code>, ainsi que les formes
   <code class="literal">FETCH <em class="replaceable"><code>nombre</code></em></code> et
   <code class="literal">FETCH ALL</code>, dans lesquelles <code class="literal">FORWARD</code> est implicite, sont
   des extensions <span class="productname">PostgreSQL</span>.
  </p><p>
   Le standard SQL n'autorise que <code class="literal">FROM</code> devant le nom du
   curseur ; la possibilité d'utiliser <code class="literal">IN</code>, ou de les
   laisser, est une extension.
  </p></div>

## Voir aussi { id="id-1.9.3.149.12" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-close.html" title="CLOSE"><span class="refentrytitle">CLOSE</span></a>, <a class="xref" href="sql-declare.html" title="DECLARE"><span class="refentrytitle">DECLARE</span></a>, <a class="xref" href="sql-move.html" title="MOVE"><span class="refentrytitle">MOVE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-explain.html" title="EXPLAIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> EXPLAIN</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-fetch.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-grant.html" title="GRANT">GRANT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-fetch.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/fetch.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
