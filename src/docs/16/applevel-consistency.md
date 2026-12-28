---
title: "13.4. Vérification de cohérence des données au niveau de l'application"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="mvcc.html">Contrôle d'accès simultané</a></span> » <span class="breadcrumb-node">Vérification de cohérence des données au niveau de l'application</span><div class="supported-versions">Supported Versions: <a href="../18/applevel-consistency.html">18</a> / <a href="../17/applevel-consistency.html">17</a> / <strong>16</strong> / <a href="../15/applevel-consistency.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="explicit-locking.html" title="13.3. Verrouillage explicite"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 13.3. Verrouillage explicite</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="mvcc.html" title="Chapitre 13. Contrôle d&#x27;accès simultané"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/applevel-consistency.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="mvcc-serialization-failure-handling.html" title="13.5. Gestion des échecs de sérialisation">13.5. Gestion des échecs de sérialisation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 13\.4\. Vérification de cohérence des données au niveau de l'application { id="APPLEVEL-CONSISTENCY" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="applevel-consistency.html#SERIALIZABLE-CONSISTENCY">13.4.1. Garantir la Cohérence avec des Transactions Serializable</a></span></dt><dt><span class="sect2"><a href="applevel-consistency.html#NON-SERIALIZABLE-CONSISTENCY">13.4.2. Garantir la Cohérence avec des Verrous Bloquants Explicites</a></span></dt></dl></div><p>
   Il est très difficile d'implémenter des règles de gestion sur l'intégrité
   des données en utilisant des transactions Read Committed parce que la vue
   des données est changeante avec chaque ordre, et même un seul ordre peut
   ne pas se cantonner à son propre instantané si un conflit en écriture
   se produit.
  </p><p>
   Bien qu'une transaction Repeatable Read ait une vue stable des
   données dans toute la durée de son exécution, il y a un problème
   subtil quand on utilise les instantanés <acronym class="acronym">MVCC</acronym> pour
   vérifier la cohérence des données, impliquant quelque chose connu
   sous le nom de <em class="firstterm">conflits lecture/écriture</em>. Si
   une transaction écrit des données et qu'une transaction
   concurrente essaie de lire la même donnée (que ce soit avant ou
   après l'écriture), elle ne peut pas voir le travail de l'autre
   transaction. Le lecteur donne donc l'impression de s'être exécuté
   le premier, quel que soit celui qui a commencé le premier ou qui a
   validé le premier. Si on s'en tient là, ce n'est pas un problème,
   mais si le lecteur écrit aussi des données qui sont lues par
   une transaction concurrente, il y a maintenant une transaction qui
   semble s'être exécutée avant les transactions précédemment
   mentionnées. Si la transaction qui semble s'être exécutée en
   dernier valide en premier, il est très facile qu'un cycle apparaisse
   dans l'ordre d'exécution des transactions. Quand un cycle de ce
   genre apparaît, les contrôles d'intégrité ne fonctionneront pas
   correctement sans aide.
  </p><p>
   Comme mentionné dans <a class="xref" href="transaction-iso.html#XACT-SERIALIZABLE" title="13.2.3. Niveau d'Isolation Serializable">Section 13.2.3</a>, les
   transactions Serializable ne sont que des transactions Repeatable
   Read qui ajoutent une supervision non bloquante de formes dangereuses
   de conflits lecture/écriture. Quand une de ces formes est détectée
   qui pourrait entraîner un cycle dans l'ordre apparent d'exécution,
   une des transactions impliquées est annulée pour casser le cycle.
  </p></div>

### 13\.4\.1\. Garantir la Cohérence avec des Transactions Serializable { id="SERIALIZABLE-CONSISTENCY" }

<div class="pgContent"><p>
    Si le niveau d'isolation de transactions Serializable est utilisé
    pour toutes les écritures et toutes les lectures qui ont besoin
    d'une vue cohérente des données, aucun autre effort n'est requis
    pour garantir la cohérence. Un logiciel d'un autre environnement
    écrit pour utiliser des transactions Serializable pour garantir
    la cohérence devrait <span class="quote">« <span class="quote">fonctionner sans modification</span> »</span>
    de ce point de vue dans <span class="productname">PostgreSQL</span>.
   </p><p>
    L'utilisation de cette technique évitera de créer une
    charge de travail inutile aux développeurs d'applications
    si le logiciel utilise un framework qui réessaie automatiquement
    les transactions annulées pour échec de sérialisation.
    Cela pourrait être une bonne idée de
    positionner <code class="literal">default_transaction_isolation</code> à
    <code class="literal">serializable</code>. Il serait sage, par ailleurs, de
    vous assurer qu'aucun autre niveau d'isolation n'est utilisé, soit
    par inadvertance, soit pour contourner les contrôles d'intégrité,
    en vérifiant les niveaux d'isolations dans les triggers.
   </p><p>
    Voyez <a class="xref" href="transaction-iso.html#XACT-SERIALIZABLE" title="13.2.3. Niveau d'Isolation Serializable">Section 13.2.3</a> pour des suggestions sur
    les performances.
   </p><div class="warning"><h3 class="title">Attention : transactions sérialisables et réplication
     de données</h3><p>
     Ce niveau de protection de l'intégrité en utilisant
     des transactions Serializable ne s'étend pour le moment pas
     jusqu'au mode standby (<a class="xref" href="hot-standby.html" title="27.4. Hot Standby">Section 27.4</a>) ou aux réplicas
     logiques. Pour cette
     raison, les utilisateurs du hot standby ou de réplication logique
     voudront peut-être utiliser le niveau
     Repeatable Read et un verrouillage explicite sur le primaire.
    </p></div></div>

### 13\.4\.2\. Garantir la Cohérence avec des Verrous Bloquants Explicites { id="NON-SERIALIZABLE-CONSISTENCY" }

<div class="pgContent"><p>
    Quand des écritures non sérialisables sont possibles, pour garantir
    la validité courante d'un enregistrement et le protéger contre
    des mises à jour concurrentes, on doit utiliser <code class="command">SELECT
     FOR UPDATE</code>, <code class="command">SELECT FOR SHARE</code>, ou un
    ordre <code class="command">LOCK TABLE</code> approprié. (<code class="command">SELECT
     FOR UPDATE</code> et <code class="command">SELECT FOR SELECT</code> ne
    verrouillent que les lignes retournées contre les mises à jour
    concurrentes, tandis que <code class="command">LOCK TABLE</code> verrouille
    toute la table.) Cela doit être pris en considération quand
    vous portez des applications <span class="productname">PostgreSQL</span>
    à partir d'autres environnements.
   </p><p>
    Il est aussi important de noter pour ceux qui convertissent à
    partir d'autres environnements le fait que <code class="command">SELECT
     FOR UPDATE</code> ne garantit pas qu'une transaction
    concurrente ne mettra pas à jour ou n'effacera
    pas l'enregistrement sélectionné. Pour faire cela dans
    <span class="productname">PostgreSQL</span>, vous devez réellement modifier
    l'enregistrement, même si vous n'avez pas besoin de modifier une
    valeur. <code class="command">SELECT FOR UPDATE</code> <span class="emphasis"><em>empêche
     temporairement</em></span> les autres transactions d'acquérir
    le même verrou ou d'exécuter un <code class="command">UPDATE</code>
    ou <code class="command">DELETE</code> qui modifierait l'enregistrement
    verrouillé, mais une fois que la transaction possédant ce verrou
    valide ou annule, une transaction bloquée pourra continuer avec son
    opération en conflit, sauf si un réel <code class="command">UPDATE</code>
    de l'enregistrement a été effectué pendant que le verrou était
    possédé.
   </p><p>
    Les vérifications globales de validité demandent davantage de
    réflexion sous un <acronym class="acronym">MVCC</acronym> non sérialisable. Par
    exemple, une application bancaire pourrait vouloir vérifier que
    la somme de tous les crédits d'une table est égale à la somme
    de tous les débits d'une autre, alors que les deux tables sont
    en cours de mise à jour. La comparaison des résultats de deux
    <code class="literal">SELECT sum(...)</code> successifs ne fonctionnera pas
    correctement en mode Read Committed, puisque la seconde requête
    inclura probablement les résultats de transactions non prises en
    compte dans la première. Effectuer les deux sommes dans une seule
    transaction repeatable read donnera uniquement une image précise des effets
    des transactions qui ont validé avant le début de la
    transaction repeatable read — mais on pourrait légitimement
    se demander si la réponse est toujours valide au moment où elle
    est fournie. Si la transaction repeatable read a elle-même effectué
    des modifications avant d'effectuer le test de cohérence, l'utilité
    de la vérification devient encore plus sujette à caution, puisque
    maintenant elle inclut des modifications depuis le début de la
    transaction, mais pas toutes. Dans ce genre de cas, une personne
    prudente pourra vouloir verrouiller toutes les tables nécessaires
    à la vérification, afin d'avoir une vision incontestable de
    la réalité courante. Un mode <code class="literal">SHARE</code> (ou plus
    élevé) garantit qu'il n'y a pas de changements non validés dans
    la table verrouillée, autres que ceux de la transaction courante.
   </p><p>
    Notez aussi que si on se fie au verrouillage explicite pour
    empêcher les mises à jour concurrentes, on devrait soit utiliser
    Read Committed, soit utiliser Repeatable Read et faire attention
    à obtenir les verrous avant d'effectuer les requêtes. Un verrou
    obtenu par une transaction repeatable read garantit qu'aucune autre
    transaction modifiant la table n'est en cours d'exécution, mais si
    l'instantané vu par la transaction est antérieur à l'obtention du
    verrou, il pourrait aussi précéder des modifications maintenant
    validées dans la table. Un instantané de transaction repeatable
    read est en fait figé à l'exécution de sa première requête ou
    commande de modification de données (<code class="literal">SELECT</code>,
    <code class="literal">INSERT</code>, <code class="literal">UPDATE</code>, ou
    <code class="literal">DELETE</code>), il est donc possible d'obtenir les
    verrous explicitement avant que l'instantané ne soit figé.
   </p><p>
    Le niveau d'isolation Serializable est implémenté en utilisant une
    technique connue dans la littérature académique sur les bases de données
    sous le nom de Serializable Snapshot Isolation, qui ajoute à une isolation
    de snapshot en ajoutant des vérifications sur les anomalies de
    sérialisation. Quelques différences dans le comportement et les
    performances sont observables si on le compare à d'autres systèmes qui
    utilisent une technique de verrouillage traditionnelle. Merci de lire
    <a class="xref" href="biblio.html#PORTS12">[ports12]</a> pour des informations détaillées.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="explicit-locking.html" title="13.3. Verrouillage explicite"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 13.3. Verrouillage explicite</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="mvcc.html" title="Chapitre 13. Contrôle d&#x27;accès simultané"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/applevel-consistency.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="mvcc-serialization-failure-handling.html" title="13.5. Gestion des échecs de sérialisation">13.5. Gestion des échecs de sérialisation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/applevel-consistency.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/mvcc.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
