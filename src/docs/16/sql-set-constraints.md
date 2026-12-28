---
title: "SET CONSTRAINTS"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SET CONSTRAINTS</span><div class="supported-versions">Supported Versions: <a href="../18/sql-set-constraints.html">18</a> / <a href="../17/sql-set-constraints.html">17</a> / <strong>16</strong> / <a href="../15/sql-set-constraints.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-set.html" title="SET"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SET</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-set-constraints.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-set-role.html" title="SET ROLE">SET ROLE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-SET-CONSTRAINTS"></a><div class="titlepage"></div><a id="id-1.9.3.175.1" class="indexterm"></a></div>

## <span class="refentrytitle" id="SQL-SET-CONSTRAINTS-TITLE">SET CONSTRAINTS</span>

<div class="pgContent"><p>SET CONSTRAINTS — initialise le moment de vérification de contrainte de la transaction en
   cours</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">SET CONSTRAINTS { ALL | <em class="replaceable"><code>nom</code></em> [, ...] } { DEFERRED | IMMEDIATE }
  </pre></div>

## Description { id="id-1.9.3.175.5" }

<div class="pgContent"><p>
   <code class="command">SET CONSTRAINTS</code> initialise le comportement de la
   vérification des contraintes dans la transaction en cours.
   Les contraintes <code class="literal">IMMEDIATE</code> sont vérifiées à la fin de
   chaque instruction. Les contraintes <code class="literal">DEFERRED</code> ne sont
   vérifiées qu'à la validation de la transaction. Chaque contrainte a son
   propre mode <code class="literal">IMMEDIATE</code> ou <code class="literal">DEFERRED</code>.
  </p><p>
   À la création, une contrainte se voit donner une des trois
   caractéristiques : <code class="literal">DEFERRABLE INITIALLY DEFERRED</code>,
   <code class="literal">DEFERRABLE INITIALLY IMMEDIATE</code> ou
   <code class="literal">NOT DEFERRABLE</code>. La troisième forme est toujours
   <code class="literal">IMMEDIATE</code> et n'est pas affectée par la commande
   <code class="command">SET CONSTRAINTS</code>. Les deux premières classes commencent
   chaque transaction dans le mode indiqué mais leur comportement peut changer à
   l'intérieur d'une transaction par <code class="command">SET CONSTRAINTS</code>.
  </p><p>
   <code class="command">SET CONSTRAINTS</code> avec une liste de noms de contraintes
   modifie le mode de ces contraintes (qui doivent toutes être différables).
   Chaque nom de contrainte peut être qualifié d'un schéma.
   Le chemin de recherche des schémas est utilisé pour trouver le premier
   nom correspondant si aucun nom de schéma n'a été indiqué.
   <code class="command">SET CONSTRAINTS ALL</code> modifie le mode de toutes les
   contraintes déférables.
  </p><p>
   Lorsque <code class="command">SET CONSTRAINTS</code> modifie le mode d'une contrainte
   de <code class="literal">DEFERRED</code> à <code class="literal">IMMEDIATE</code>, le nouveau
   mode prend effet rétroactivement : toute modification de données qui
   aurait été vérifiée à la fin de la transaction est en fait vérifiée lors de
   l'exécution de la commande <code class="command">SET CONSTRAINTS</code>. Si une
   contrainte est violée, la commande <code class="command">SET CONSTRAINTS</code> échoue
   (et ne change pas le mode de contrainte). Du coup, <code class="command">SET
    CONSTRAINTS</code> peut être utilisée pour forcer la vérification de
   contraintes à un point spécifique d'une transaction.
  </p><p>
   Actuellement, seules les contraintes <code class="literal">UNIQUE</code>,
   <code class="literal">PRIMARY KEY</code>, <code class="literal">REFERENCES</code> (clé
   étrangère) et <code class="literal">EXCLUDE</code> sont affectées par ce paramètre.
   Les contraintes <code class="literal">NOT NULL</code> et <code class="literal">CHECK</code>
   sont toujours vérifiées immédiatement quand une ligne est insérée ou
   modifiée (<span class="emphasis"><em>pas</em></span> à la fin de l'instruction). Les
   contraintes uniques et d'exclusion qui n'ont pas été déclarées
   <code class="literal">DEFERRABLE</code> sont aussi vérifiées immédiatement.
  </p><p>
   Le déclenchement des triggers qui sont déclarés comme des <span class="quote">« <span class="quote">triggers
    de contraintes</span> »</span> est aussi contrôlé par ce paramètre  --  ils se
   déclenchent au même moment que la contrainte associée devait être vérifiée.
  </p></div>

## Notes { id="id-1.9.3.175.6" }

<div class="pgContent"><p>
   Comme <span class="productname">PostgreSQL</span> ne nécessite pas les noms de
   contraintes d'être uniques à l'intérieur d'un schéma (mais seulement par
   tables), il est possible qu'il y ait plus d'une correspondance pour un
   nom de contrainte spécifié. Dans ce cas, <code class="command">SET CONSTRAINTS</code>
   agira sur toutes les correspondances. Pour un nom sans qualification de
   schéma, une fois qu'une ou plusieurs correspondances ont été trouvées dans
   les schémas du chemin de recherche, les autres schémas du chemin ne sont pas
   testés.
  </p><p>
   Cette commande altère seulement le comportement des contraintes à l'intérieur
   de la transaction en cours. Exécuter cette commande en dehors d'un bloc de
   transaction cause l'émission d'un message d'avertissement mais n'a pas
   d'autres effets.
  </p></div>

## Compatibilité { id="id-1.9.3.175.7" }

<div class="pgContent"><p>
   Cette commande est compatible avec le comportement défini par le standard
   SQL en dehors du fait que, dans <span class="productname">PostgreSQL</span>, il
   ne s'applique pas aux contraintes <code class="literal">NOT NULL</code> et
   <code class="literal">CHECK</code>. De plus, <span class="productname">PostgreSQL</span>
   vérifie les contraintes uniques non déferrables immédiatement, pas à la
   fin de l'instruction comme le standard le suggère.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-set.html" title="SET"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SET</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-set-constraints.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-set-role.html" title="SET ROLE">SET ROLE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-set-constraints.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/set_constraints.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
