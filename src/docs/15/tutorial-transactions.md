---
title: "3.4. Transactions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-advanced.html">Fonctionnalités avancées</a></span> » <span class="breadcrumb-node">Transactions</span><div class="supported-versions">Supported Versions: <a href="../18/tutorial-transactions.html">18</a> / <a href="../17/tutorial-transactions.html">17</a> / <a href="../16/tutorial-transactions.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="tutorial-fk.html" title="3.3. Clés étrangères"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 3.3. Clés étrangères</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-advanced.html" title="Chapitre 3. Fonctionnalités avancées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/tutorial-transactions.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-window.html" title="3.5. Fonctions de fenêtrage">3.5. Fonctions de fenêtrage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 3\.4\. Transactions { id="TUTORIAL-TRANSACTIONS" }

<div class="pgContent"><a id="id-1.4.5.5.2" class="indexterm"></a><p>
    Les <em class="firstterm">transactions</em> sont un concept fondamental de tous
    les systèmes de bases de données. Une transaction assemble plusieurs étapes
    en une seule opération tout ou rien. Les états intermédiaires entre les
    étapes ne sont pas visibles par les transactions concurrentes. De plus, si
    un échec survient qui empêche le succès de la transaction, alors aucune des
    étapes n'affecte la base de données.
   </p><p>
    Si l'on considère, par exemple, la base de données d'une banque qui
    contient le solde de différents comptes clients et le solde total des
    dépôts par branches et que l'on veut enregistrer un virement de 100
    euros du compte d'Alice vers celui de Bob, les commandes SQL peuvent
    ressembler à cela (après simplification) :

</p></div>

```sql
UPDATE comptes SET balance = balance - 100.00
    WHERE nom = 'Alice';
UPDATE branches SET balance = balance - 100.00
    WHERE nom = (SELECT nom_branche FROM comptes WHERE nom = 'Alice');
UPDATE comptes SET balance = balance + 100.00
    WHERE nom = 'Bob';
UPDATE branches SET balance = balance + 100.00
    WHERE nom = (SELECT nom_branche FROM comptes WHERE nom = 'Bob');
```

<div class="pgContent"><p>
   </p><p>
    Ce ne sont pas les détails des commandes qui importent ici ; le point
    important est la nécessité de plusieurs mises à jour séparées pour
    accomplir cette opération assez simple. Les employés de la banque veulent
    être assurés que, soit toutes les commandes sont effectuées, soit aucune ne
    l'est. Il n'est pas envisageable que, suite à une erreur du système, Bob
    reçoive 100 euros qui n'ont pas été débités du compte d'Alice. De la même
    façon, Alice ne restera pas longtemps une cliente fidèle si elle est
    débitée du montant sans que celui-ci ne soit crédité sur le compte de Bob.
    Il est important de garantir que si quelque chose se passe mal, aucune des
    étapes déjà exécutées n'est prise en compte. Le regroupement des mises à
    jour au sein d'une <em class="firstterm">transaction</em> apporte cette
    garantie. Une transaction est dite <em class="firstterm">atomique</em> :
    du point de vue des autres transactions, elle passe complètement ou pas du
    tout.
   </p><p>
    Il est également nécessaire de garantir qu'une fois la transaction terminée
    et validée par la base de données, les transactions sont enregistrées
    définitivement et ne peuvent être perdues, même si une panne survient peu
    après. Ainsi, si un retrait d'argent est effectué par Bob, il ne faut
    absolument pas que le débit de son compte disparaisse suite à une panne
    survenant juste après son départ de la banque. Une base de données
    transactionnelle garantit que toutes les mises à jour faites lors d'une
    transaction sont stockées de manière persistante (c'est-à-dire sur disque)
    avant que la transaction ne soit déclarée validée.
   </p><p>
    Une autre propriété importante des bases de données transactionnelles est
    en relation étroite avec la notion de mises à jour atomiques : quand
    plusieurs transactions sont lancées en parallèle, aucune d'entre elles ne
    doit être capable de voir les modifications incomplètes effectuées par les
    autres. Ainsi, si une transaction calcule le total de toutes les branches,
    inclure le débit de la branche d'Alice sans le crédit de la branche de Bob,
    ou vice-versa, est une véritable erreur. Les transactions doivent donc être
    tout ou rien, non seulement pour leur effet persistant sur la base de
    données, mais aussi pour leur visibilité au moment de leur exécution. Les
    mises à jour faites jusque-là par une transaction ouverte sont invisibles
    aux autres transactions jusqu'à la fin de celle-ci. À ce moment, toutes les
    mises à jour deviennent simultanément visibles.
   </p><p>
    Sous <span class="productname">PostgreSQL</span>, une transaction est déclarée
    en entourant les commandes SQL de la transaction par les commandes
    <code class="command">BEGIN</code> et <code class="command">COMMIT</code>. La transaction
    bancaire ressemble alors à ceci :

</p></div>

```sql
BEGIN;
UPDATE comptes SET balance = balance - 100.00
    WHERE nom = 'Alice';
-- etc etc
COMMIT;
```

<div class="pgContent"><p>
   </p><p>
    Si, au cours de la transaction, il est décidé de ne pas valider (peut-être
    la banque s'aperçoit-elle que la balance d'Alice passe en négatif), la
    commande <code class="command">ROLLBACK</code> peut être utilisée à la place de
    <code class="command">COMMIT</code>. Toutes les mises à jour réalisées jusque-là sont
    alors annulées.
   </p><p>
    En fait, <span class="productname">PostgreSQL</span> traite chaque instruction
    SQL comme si elle était exécutée dans une transaction. En l'absence de
    commande <code class="command">BEGIN</code> explicite, chaque instruction
    individuelle se trouve implicitement entourée d'un <code class="command">BEGIN</code>
    et (en cas de succès) d'un <code class="command">COMMIT</code>. Un groupe
    d'instructions entourées par <code class="command">BEGIN</code> et
    <code class="command">COMMIT</code> est parfois appelé <em class="firstterm">bloc
    transactionnel</em>.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Quelques bibliothèques clientes lancent les commandes
     <code class="command">BEGIN</code> et <code class="command">COMMIT</code> automatiquement.
     L'utilisateur bénéficie alors des effets des blocs transactionnels sans
     les demander. Vérifiez la documentation de l'interface que vous utilisez.
    </p></div><p>
    Il est possible d'augmenter la granularité du contrôle des instructions au
    sein d'une transaction en utilisant des <em class="firstterm">points de
    retournement</em> (<span class="foreignphrase"><em class="foreignphrase">savepoint</em></span>).
    Ceux-ci permettent d'annuler des parties de la transaction tout en validant
    le reste. Après avoir défini un point de retournement à l'aide de
    <code class="command">SAVEPOINT</code>, les instructions exécutées depuis ce point
    peuvent, au besoin, être annulées avec <code class="command">ROLLBACK TO</code>.
    Toutes les modifications de la base de données effectuées par la
    transaction entre le moment où le point de retournement a été défini et
    celui où l'annulation est demandée sont annulées, mais les modifications
    antérieures à ce point sont conservées.
   </p><p>
    Le retour à un point de retournement ne l'annule pas. Il reste défini et
    peut donc être utilisé plusieurs fois. À l'inverse, lorsqu'il n'est plus
    nécessaire de revenir à un point de retournement particulier, il peut être
    relâché, ce qui permet de libérer des ressources système. Il faut savoir
    toutefois que relâcher un point de retournement ou y revenir relâche tous
    les points de retournement qui ont été définis après.
   </p><p>
    Tout ceci survient à l'intérieur du bloc de transaction, et n'est donc pas
    visible par les autres sessions en cours sur la base de données. Si le
    bloc est validé, et à ce moment-là seulement, toutes les actions validées
    deviennent immédiatement visibles par les autres sessions, tandis que les
    actions annulées ne le seront jamais.
   </p><p>
    Reconsidérant la base de données de la banque, on peut supposer vouloir
    débiter le compte d'Alice de $100.00, somme à créditer sur le compte de Bob,
    mais considérer plus tard que c'est le compte de Wally qu'il convient de
    créditer. À l'aide des points de retournement, cela peut se dérouler
    ainsi :

</p></div>

```sql
BEGIN;
UPDATE comptes SET balance = balance - 100.00
    WHERE nom = 'Alice';
SAVEPOINT mon_pointdesauvegarde;
UPDATE comptes SET balance = balance + 100.00
    WHERE nom = 'Bob';
-- oups ... oublions ça et créditons le compte de Wally
ROLLBACK TO mon_pointdesauvegarde;
UPDATE comptes SET balance = balance + 100.00
    WHERE nom = 'Wally';
COMMIT;
```

<div class="pgContent"><p>
   </p><p>
    Cet exemple est bien sûr très simplifié, mais de nombreux contrôles sont
    réalisables au sein d'un bloc de transaction grâce à l'utilisation des
    points de retournement. Qui plus est, <code class="command">ROLLBACK TO</code> est le
    seul moyen de regagner le contrôle d'un bloc de transaction placé dans un
    état d'annulation par le système du fait d'une erreur. C'est plus rapide
    que de tout annuler pour tout recommencer.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="tutorial-fk.html" title="3.3. Clés étrangères"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 3.3. Clés étrangères</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-advanced.html" title="Chapitre 3. Fonctionnalités avancées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/tutorial-transactions.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-window.html" title="3.5. Fonctions de fenêtrage">3.5. Fonctions de fenêtrage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/tutorial-transactions.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/advanced.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
