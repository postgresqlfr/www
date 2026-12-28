---
title: "11.8. Index partiels"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Index partiels</span><div class="supported-versions">Supported Versions: <a href="../18/indexes-partial.html">18</a> / <a href="../17/indexes-partial.html">17</a> / <a href="../16/indexes-partial.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="indexes-expressional.html" title="11.7. Index d&#x27;expressions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 11.7. Index d&#x27;expressions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/indexes-partial.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexes-index-only-scans.html" title="11.9. Parcours d&#x27;index seul et index couvrants">11.9. Parcours d&#x27;index seul et index couvrants <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 11\.8\. Index partiels { id="INDEXES-PARTIAL" }

<div class="pgContent"><a id="id-1.5.10.11.2" class="indexterm"></a><p>
   Un <em class="firstterm">index partiel</em> est un index construit sur un
   sous-ensemble d'une table ; le sous-ensemble est défini par une expression
   conditionnelle (appelée <em class="firstterm">prédicat</em> de l'index
   partiel). L'index ne contient des entrées que pour les lignes de la
   table qui satisfont au prédicat. Les index partiels sont une fonctionnalité
   spécialisée, mais ils trouvent leur utilité dans de nombreuses situations.
  </p><p>
   Une raison majeure à l'utilisation d'index partiels est d'éviter
   d'indexer les valeurs courantes. Puisqu'une requête qui recherche une
   valeur courante (qui correspond à plus de quelques pour cents de toutes
   les lignes) n'utilise, de toute façon, pas cet index, il ne sert à rien
   de garder ces lignes dans l'index. Cela réduit la taille de l'index,
   ce qui accélérera les requêtes qui l'utilisent. Cela accélère aussi nombre
   d'opérations de mise à jour de la table, car l'index n'a pas à être
   mis à jour à chaque fois. L'<a class="xref" href="indexes-partial.html#INDEXES-PARTIAL-EX1" title="Exemple 11.1. Mettre en place un index partiel pour exclure des valeurs courantes">Exemple 11.1</a> montre une
   application possible de cette idée.
  </p><div class="example" id="INDEXES-PARTIAL-EX1"><p class="title"><strong>Exemple 11.1. Mettre en place un index partiel pour exclure des valeurs courantes</strong></p><div class="example-contents"><p>
    Soit l'enregistrement d'un journal d'accès à un serveur web dans une base de données.
    La plupart des accès proviennent de classes d'adresses IP internes à
    l'organisation, mais certaines proviennent de l'extérieur (des employés connectés
    par modem, par exemple).
    Si les recherches par adresses IP concernent essentiellement les accès
    extérieurs, il est inutile d'indexer les classes
    d'adresses IP qui correspondent au sous-réseau de l'organisation.

   </p><p>
    Si la table ressemble à :
</p><pre class="programlisting">CREATE TABLE access_log (
    url varchar,
    client_ip inet,
    ...
);</pre><p>
   </p><p>
    Pour créer un index partiel qui corresponde à l'exemple, il faut utiliser
    une commande comme celle-ci :
</p><pre class="programlisting">CREATE INDEX access_log_client_ip_ix ON access_log (client_ip)
    WHERE NOT (client_ip &gt; inet '192.168.100.0' AND
               client_ip &lt; inet '192.168.100.255');</pre><p>
   </p><p>
    Une requête typique qui peut utiliser cet index est :
</p><pre class="programlisting">SELECT *
FROM access_log
WHERE url = '/index.html' AND client_ip = inet '212.78.10.32';</pre><p>
    Ici l'adresse IP de la requête est couverte par un index partiel. La
    requête suivante ne peut pas utiliser l'index partiel, puisqu'elle utilise
    une adresse IP qui est exclue de l'index :
</p><pre class="programlisting">SELECT *
FROM access_log
WHERE url = '/index.html' AND client_ip = inet '192.168.100.23';</pre><p>
   </p><p>
    Ce type d'index partiel nécessite que les valeurs courantes
    soient prédéterminées, de façon à ce que ce type d'index soit mieux utilisé
    avec une distribution des données qui ne change pas. Les index peuvent être
    recréés occasionnellement pour s'adapter aux nouvelles distributions de
    données, mais cela ajoute de la maintenance.
   </p></div></div><br class="example-break" /><p>
   Une autre utilisation possible d'index partiel revient à exclure des
   valeurs de l'index qui ne correspondent pas aux requêtes courantes ;
   ceci est montré dans l'<a class="xref" href="indexes-partial.html#INDEXES-PARTIAL-EX2" title="Exemple 11.2. Mettre en place un index partiel pour exclure les valeurs inintéressantes">Exemple 11.2</a>. Cette méthode
   donne les mêmes avantages que la précédente, mais empêche l'accès par l'index aux valeurs
   <span class="quote">« <span class="quote">sans intérêt</span> »</span>. Évidemment, mettre en place des index partiels
   pour ce genre de scénarios nécessite beaucoup de soin et d'expérimentation.
  </p><div class="example" id="INDEXES-PARTIAL-EX2"><p class="title"><strong>Exemple 11.2. Mettre en place un index partiel pour exclure les valeurs inintéressantes</strong></p><div class="example-contents"><p>
    Soit une table qui contient des commandes facturées et des
    commandes non facturées, avec les commandes non facturées qui ne prennent
    qu'une petite fraction de l'espace dans la table, et qui sont les
    plus accédées. Il est possible d'améliorer les
    performances en créant un index limité aux lignes non facturées.
    La commande pour créer l'index ressemble à :
</p><pre class="programlisting">CREATE INDEX index_commandes_nonfacturees ON commandes (no_commande)
    WHERE facturee is not true;</pre><p>
   </p><p>
    La requête suivante utilise cet index :
</p><pre class="programlisting">SELECT * FROM commandes WHERE facturee is not true AND no_commande &lt; 10000;</pre><p>
    Néanmoins, l'index peut aussi être utilisé dans des requêtes qui
    n'utilisent pas <code class="structfield">no_commande</code>, comme :
</p><pre class="programlisting">SELECT * FROM commandes WHERE facturee is not true AND montant &gt; 5000.00;</pre><p>
    Ceci n'est pas aussi efficace qu'un index partiel sur la colonne
    <code class="structfield">montant</code>, car le système doit lire l'index en entier.
    Néanmoins, s'il y a assez peu de commandes non facturées, l'utilisation
    de cet index partiel pour trouver les commandes non facturées peut être
    plus efficace.
   </p><p>
    La requête suivante ne peut pas utiliser cet index :
</p><pre class="programlisting">SELECT * FROM commandes WHERE no_commande = 3501;</pre><p>
    La commande 3501 peut faire partie des commandes facturées ou
    non facturées.
   </p></div></div><br class="example-break" /><p>
   L'<a class="xref" href="indexes-partial.html#INDEXES-PARTIAL-EX2" title="Exemple 11.2. Mettre en place un index partiel pour exclure les valeurs inintéressantes">Exemple 11.2</a> illustre aussi le fait que la colonne
   indexée et la colonne utilisée dans le prédicat ne sont pas nécessairement
   les mêmes. <span class="productname">PostgreSQL</span> supporte tous les
   prédicats sur les index partiels, tant que ceux-ci ne portent que sur des
   champs de la table indexée. Néanmoins, il faut se rappeler que le prédicat doit
   correspondre aux conditions utilisées dans les requêtes qui sont supposées
   profiter de l'index. Pour être précis, un index partiel ne peut être utilisé
   pour une requête que si le système peut reconnaître que la clause
   <code class="literal">WHERE</code> de la requête implique mathématiquement le prédicat de
   l'index.
   <span class="productname">PostgreSQL</span> n'a pas de méthode sophistiquée de
   démonstration de théorème pour reconnaître que des expressions apparemment
   différentes sont mathématiquement équivalentes. (Non seulement une telle
   méthode générale de démonstration serait extrêmement complexe à créer,
   mais, en plus, elle serait probablement trop lente pour être d'une quelconque
   utilité).
   Le système peut reconnaître des implications d'inégalités simples, par
   exemple <span class="quote">« <span class="quote">x &lt; 1</span> »</span> implique <span class="quote">« <span class="quote">x &lt; 2</span> »</span> ;
   dans les autres cas,
   la condition du prédicat doit correspondre exactement à une partie de la
   clause <code class="literal">WHERE</code> de la requête, sans quoi l'index ne peut pas
   être considéré comme utilisable. La correspondance prend place lors de l'exécution
   de la planification de la requête, pas lors de l'exécution. À ce titre, les
   clauses de requêtes à paramètres ne fonctionnent pas avec un index partiel.
   Par exemple, une requête préparée avec un paramètre peut indiquer
   <span class="quote">« <span class="quote">x &lt; ?</span> »</span> qui n'implique jamais
   <span class="quote">« <span class="quote">x &lt; 2</span> »</span> pour toutes les valeurs possibles du paramètre.
  </p><p>
   Un troisième usage possible des index partiels ne nécessite pas que
   l'index soit utilisé dans des requêtes. L'idée ici est de créer un index
   d'unicité sur un sous-ensemble de la table, comme dans l'<a class="xref" href="indexes-partial.html#INDEXES-PARTIAL-EX3" title="Exemple 11.3. Mettre en place un index d'unicité partielle">Exemple 11.3</a>. Cela permet de mettre en place une unicité
   parmi le sous-ensemble des lignes de la table qui satisfont au prédicat,
   sans contraindre les lignes qui n'y satisfont pas.
  </p><div class="example" id="INDEXES-PARTIAL-EX3"><p class="title"><strong>Exemple 11.3. Mettre en place un index d'unicité partielle</strong></p><div class="example-contents"><p>
    Soit une table qui décrit des résultats de tests.
    On souhaite s'assurer qu'il n'y a qu'une seule entrée
    <span class="quote">« <span class="quote">succès</span> »</span> (succes) pour chaque combinaison de sujet et de
    résultat, alors qu'il peut y avoir un nombre quelconque d'entrées
    <span class="quote">« <span class="quote">echec</span> »</span>. Une façon de procéder :
</p><pre class="programlisting">CREATE TABLE tests (
    sujet text,
    resultat text,
    succes boolean,
    ...
);

CREATE UNIQUE INDEX contrainte_tests_reussis ON tests (sujet, resultat)
    WHERE succes;</pre><p>
    C'est une méthode très efficace quand il y a peu de tests réussis et
    beaucoup de tests en échec. Il est aussi possible de permettre une seule
    valeur NULL dans une colonne en créant un index partiel unique avec une
    restriction <code class="literal">IS NULL</code>.
   </p></div></div><br class="example-break" /><p>
   Enfin, un index partiel peut aussi être utilisé pour surcharger les
   choix de plan d'exécution de requêtes du système.
   De plus, des jeux de données à distribution particulière peuvent inciter le
   système à utiliser un index alors qu'il ne le devrait pas.
   Dans ce cas, on peut mettre en place l'index de telle façon qu'il ne soit
   pas utilisé pour la requête qui pose problème.
   Normalement, <span class="productname">PostgreSQL</span> fait des choix d'usage d'index
   raisonnables. Par exemple, il les évite pour rechercher les valeurs communes,
   si bien que l'exemple précédent n'économise que la taille de l'index, il
   n'est pas nécessaire pour éviter l'utilisation de l'index.
   En fait, les choix de plan d'exécution incorrects doivent
   être traités comme des bogues, et être transmis à l'équipe de développement.
  </p><p>
   Mettre en place un index partiel indique une connaissance au
   moins aussi étendue que celle de l'analyseur de requêtes,
   en particulier, savoir quand un index peut être profitable.
   Une telle connaissance nécessite de l'expérience et une bonne
   compréhension du fonctionnement des index de <span class="productname">PostgreSQL</span>.
   Dans la plupart des cas, les index partiels ne représentent pas un
   gros gain par rapport aux index classiques.
   Dans certains cas, ils sont même contre-productifs, comme dans <a class="xref" href="indexes-partial.html#INDEXES-PARTIAL-EX4" title="Exemple 11.4. Ne pas utiliser les index partiels comme substitut au partitionnement">Exemple 11.4</a>.
  </p><div class="example" id="INDEXES-PARTIAL-EX4"><p class="title"><strong>Exemple 11.4. Ne pas utiliser les index partiels comme substitut au partitionnement</strong></p><div class="example-contents"><p>
    Vous pourriez être tenté de créer un gros ensemble d'index partiels
    qui ne se recouvrent pas, par exemple :

</p><pre class="programlisting">
CREATE INDEX mytable_cat_1 ON mytable (data) WHERE category = 1;
CREATE INDEX mytable_cat_2 ON mytable (data) WHERE category = 2;
CREATE INDEX mytable_cat_3 ON mytable (data) WHERE category = 3;
...
CREATE INDEX mytable_cat_<em class="replaceable"><code>N</code></em> ON mytable (data) WHERE category = <em class="replaceable"><code>N</code></em>;
   </pre><p>

   C'est une mauvaise idée ! Pratiquement à coup sûr, vous seriez mieux avec
   un seul index complet, déclaré ainsi :

   </p><pre class="programlisting">
CREATE INDEX mytable_cat_data ON mytable (category, data);
   </pre><p>

   (Placez la colonne category en premier, pour les raisons décrites dans
   <a class="xref" href="indexes-multicolumn.html" title="11.3. Index multicolonnes">Section 11.3</a>.) Bien qu'une recherche dans cet
   index plus gros pourrait avoir à descendre quelques niveaux de plus dans
   l'arbre que ce que ferait une recherche dans un index plus petit, cela
   sera certainement moins cher que ce que va coûter l'effort du planificateur
   pour sélectionner le bon index parmi tous les index. Le cœur du problème
   est que le système ne comprend pas la relation entre les index partiels
   et va laborieusement tester chaque index pour vois s'il est applicable
   à la requête courante.
  </p><p>
   Si votre table est suffisamment volumineuse pour qu'un index seul soit
   réellement une mauvaise idée, vous devriez plutôt regarder du côté du
   partitionnement (voir <a class="xref" href="ddl-partitioning.html" title="5.11. Partitionnement de tables">Section 5.11</a>). Avec ce
   mécanisme, le système comprend que les tables et les index ne se croisent
   pas, et donc de meilleures performances sont possibles.
  </p></div></div><br class="example-break" /><p>
  Plus d'informations sur les index partiels
  sont disponibles dans <a class="xref" href="biblio.html#STON89B">[ston89b]</a>, <a class="xref" href="biblio.html#OLSON93" title="Partial indexing in POSTGRES: research project">[olson93]</a>
  et <a class="xref" href="biblio.html#SESHADRI95">[seshadri95]</a>.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="indexes-expressional.html" title="11.7. Index d&#x27;expressions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 11.7. Index d&#x27;expressions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/indexes-partial.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexes-index-only-scans.html" title="11.9. Parcours d&#x27;index seul et index couvrants">11.9. Parcours d&#x27;index seul et index couvrants <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/indexes-partial.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/indices.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
