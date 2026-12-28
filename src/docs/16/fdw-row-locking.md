---
title: "59.5. Le verrouillage de ligne dans les wrappers de données distantes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="fdwhandler.html">Écrire un wrapper de données distantes</a></span> » <span class="breadcrumb-node">Le verrouillage de ligne dans les wrappers de données distantes</span><div class="supported-versions">Supported Versions: <a href="../18/fdw-row-locking.html">18</a> / <a href="../17/fdw-row-locking.html">17</a> / <strong>16</strong> / <a href="../15/fdw-row-locking.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="fdw-planning.html" title="59.4. Planification de la requête avec un wrapper de données distantes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 59.4. Planification de la requête avec un wrapper de données distantes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="fdwhandler.html" title="Chapitre 59. Écrire un wrapper de données distantes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/fdw-row-locking.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tablesample-method.html" title="Chapitre 60. Écrire une méthode d&#x27;échantillonnage de table">Chapitre 60. Écrire une méthode d&#x27;échantillonnage de table <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 59\.5\. Le verrouillage de ligne dans les wrappers de données distantes { id="FDW-ROW-LOCKING" }

<div class="pgContent"><p>
   Si le mécanisme de stockage sous-jacent à un FDW a un concept
   de verrouillage individuel des lignes pour prévenir des mises
   à jour concurrentes de ces lignes, il est généralement
   intéressant pour le FDW d'effectuer des verrouillages de
   niveau ligne avec une approximation aussi proche que possible
   de la sémantique utilisée pour les tables ordinaires de
   <span class="productname">PostgreSQL</span>. Ceci implique de multiples
   considérations.
  </p><p>
   Une décision clef à prendre est si il vaut mieux
   effectuer un <em class="firstterm">verrouillage précoce</em> ou un
   <em class="firstterm">verrouillage tardif</em>. Dans le verrouillage
   précoce, une ligne est verrouillée lorsqu'elle est récupérée
   pour la première fois à partir du stockage sous-jacent, alors
   qu'avec le verrouillage tardif, la ligne est verrouillée seulement
   lorsque le besoin est connu et nécessaire. (La différence
   survient parce que certaines lignes peuvent être abandonnées
   par des restrictions vérifiées localement ou des conditions de
   jointure.) Le verrouillage précoce est beaucoup plus simple et
   évite des allers-retours supplémentaires vers le stockage distant,
   mais il peut entraîner des verrouillages de lignes qui n'auraient pas
   eu besoin de l'être, résultant en une réduction de la concurrence
   voire même des deadlocks inattendus. De plus, le verrouillage tardif
   n'est possible seulement que si la ligne à verrouiller peut être
   identifiée de manière unique à nouveau plus tard. Idéalement,
   l'identifiant de ligne devrait identifier une version spécifique
   de la ligne, comme les TID de <span class="productname">PostgreSQL</span>
   le font.
  </p><p>
   Par défaut, <span class="productname">PostgreSQL</span>
   ignore les considérations de verrouillage lorsqu'il
   s'interface avec les FDW, mais un FDW peut effectuer un
   verrouillage précoce sans un support explicite du code du
   serveur principal. Les fonctions de l'API décrites dans le <a class="xref" href="fdw-callbacks.html#FDW-CALLBACKS-ROW-LOCKING" title="59.2.6. Routines FDW pour le verrouillage des lignes">Section 59.2.6</a>, qui ont été ajoutées dans
   la version 9.5 de <span class="productname">PostgreSQL</span>, autorise
   un FDW à utiliser un verrouillage tardif si il le désire.
  </p><p>
   Une considération supplémentaire est que dans le
   niveau d'isolation <code class="literal">READ COMMITTED</code>,
   <span class="productname">PostgreSQL</span> peut avoir besoin de vérifier
   à nouveau les restrictions et conditions de jointures avec une
   version mise à jour de certaines lignes. Vérifier à nouveau
   des conditions de jointure requiert d'obtenir à nouveau des
   copies des lignes non ciblées qui étaient auparavant jointes
   à la ligne cible. En travaillant avec des tables standards
   <span class="productname">PostgreSQL</span>, ceci est effectué en
   incluant les TID des tables non ciblées dans la liste des colonnes
   projetées via la jointure, puis en récupérant à nouveau les
   lignes non ciblées si nécessaire. Cette approche maintient
   l'ensemble des données jointes compact, mais il demande une
   capacité peu coûteuse de récupération à nouveau, ainsi qu'un TID
   qui peut identifier de manière unique la version de la ligne à
   récupérer à nouveau. Par défaut, donc, l'approche utilisée
   avec les tables distantes est d'inclure une copie de la ligne
   entière récupérée dans la liste de colonnes projetée via
   la jointure. Ceci n'impose rien au FDW mais peut entraîner des
   performances réduites des jointures par fusion ou hachage. Un FDW qui
   remplit les conditions pour récupérer à nouveau peut choisir de
   le faire.
  </p><p>
   Pour une commande <code class="command">UPDATE</code> ou
   <code class="command">DELETE</code> sur une table distante, il est recommandé
   que l'opération de <code class="literal">ForeignScan</code> sur la table cible
   effectue un verrouillage précoce sur les lignes qu'elle récupère,
   peut-être via un équivalent de la commande <code class="command">SELECT FOR
    UPDATE</code>. Un FDW peut détecter si une table est la cible
   d'une commande <code class="command">UPDATE</code>/<code class="command">DELETE</code>
   lors de la planification en comparant son relid à
   <code class="literal">root-&gt;parse-&gt;resultRelation</code>,
   ou lors de l'exécution en utilisant la fonction
   <code class="function">ExecRelationIsTargetRelation()</code>. Une possibilité
   alternative est d'effectuer un verrouillage tardif à l'intérieur
   des fonctions callback <code class="function">ExecForeignUpdate</code> ou
   <code class="function">ExecForeignDelete</code>, mais aucun support spécial
   n'est fourni pour cela.
  </p><p>
   Pour les tables distantes qui sont verrouillées par une
   commande <code class="command">SELECT FOR UPDATE/SHARE</code>, l'opération
   <code class="literal">ForeignScan</code> peut encore effectuer un verrouillage
   précoce en récupérant des lignes avec l'équivalent de la commande
   <code class="command">SELECT FOR UPDATE/SHARE</code>. Pour effectuer à la
   place un verrouillage tardif, fournissez les fonctions callback
   définies à <a class="xref" href="fdw-callbacks.html#FDW-CALLBACKS-ROW-LOCKING" title="59.2.6. Routines FDW pour le verrouillage des lignes">Section 59.2.6</a>. Dans
   <code class="function">GetForeignRowMarkType</code>, sélectionner
   l'option rowmark <code class="literal">ROW_MARK_EXCLUSIVE</code>,
   <code class="literal">ROW_MARK_NOKEYEXCLUSIVE</code>,
   <code class="literal">ROW_MARK_SHARE</code> ou
   <code class="literal">ROW_MARK_KEYSHARE</code> en fonction de la force
   du verrouillage demandé. (Le code du serveur principal agira
   de la même manière indépendamment de l'option choisie parmi
   ces quatre options.) Ailleurs, vous pouvez détecter si une
   table distante a été verrouillée par ce type de commandes en
   utilisant la fonction <code class="function">get_plan_rowmark</code> lors de
   la planification ou la fonction <code class="function">ExecFindRowMark</code>
   lors de l'exécution ; vous devez vérifier non seulement si une
   structure rowmark non nulle est renvoyée, mais également que
   son champ <code class="structfield">strength</code> n'est pas égal à
   <code class="literal">LCS_NONE</code>.
  </p><p>
   Enfin, pour les tables distantes qui sont utilisées dans une
   commande <code class="command">UPDATE</code>, <code class="command">DELETE</code>
   ou <code class="command">SELECT FOR UPDATE/SHARE</code> sans demande
   de verrouillage de ligne, vous pouvez passer outre le choix
   par défaut de copier les lignes entières dans la fonction
   <code class="function">GetForeignRowMarkType</code> en sélectionnant l'option
   <code class="literal">ROW_MARK_REFERENCE</code> lorsqu'elle voit comme valeur
   de puissance de verrouillage <code class="literal">LCS_NONE</code>. Ceci aura
   pour conséquence d'appeler <code class="function">RefetchForeignRow</code>
   avec cette valeur pour le champ <code class="structfield">markType</code> ;
   elle devrait alors récupérer à nouveau la ligne sans
   prendre aucun nouveau verrouillage. (Si vous avez une fonction
   <code class="function">GetForeignRowMarkType</code> mais ne souhaitez
   pas récupérer à nouveau des lignes non verrouillées,
   sélectionnez l'option <code class="literal">ROW_MARK_COPY</code> pour
   <code class="literal">LCS_NONE</code>.)
  </p><p>
   Voir les commentaires dans
   <code class="filename">src/include/nodes/lockoptions.h</code>,
   pour <code class="type">RowMarkType</code> et dans
   <code class="filename">src/include/nodes/plannodes.h</code>
   pour <code class="type">PlanRowMark</code>, et les
   commentaires pour <code class="type">ExecRowMark</code> dans
   <code class="filename">src/include/nodes/execnodes.h</code> pour des
   informations complémentaires.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="fdw-planning.html" title="59.4. Planification de la requête avec un wrapper de données distantes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 59.4. Planification de la requête avec un wrapper de données distantes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="fdwhandler.html" title="Chapitre 59. Écrire un wrapper de données distantes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/fdw-row-locking.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tablesample-method.html" title="Chapitre 60. Écrire une méthode d&#x27;échantillonnage de table">Chapitre 60. Écrire une méthode d&#x27;échantillonnage de table <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/fdw-row-locking.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/fdwhandler.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
