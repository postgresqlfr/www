---
title: "37.1. Aperçu du comportement des triggers"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="triggers.html">Triggers (triggers)</a></span> » <span class="breadcrumb-node">Aperçu du comportement des triggers</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/trigger-definition.html">17</a> / <a href="../16/trigger-definition.html">16</a> / <a href="../15/trigger-definition.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="triggers.html" title="Chapitre 37. Triggers (triggers)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 37. Triggers (triggers)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="triggers.html" title="Chapitre 37. Triggers (triggers)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/trigger-definition.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="trigger-datachanges.html" title="37.2. Visibilité des modifications des données">37.2. Visibilité des modifications des données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 37\.1\. Aperçu du comportement des triggers { id="TRIGGER-DEFINITION" }

<div class="pgContent"><p>
   Un trigger spécifie que la base de données doit
   exécuter automatiquement une fonction donnée chaque fois qu'un certain type d'opération est
   exécuté. Les fonctions trigger peuvent être attachées à une table (partitionnée ou non),
   une vue ou une table distante.
  </p><p>
   Sur des tables et tables distantes, les triggers peuvent être définies pour s'exécuter
   avant ou après une commande <code class="command">INSERT</code>,
   <code class="command">UPDATE</code> ou <code class="command">DELETE</code>, soit une fois par
   ligne modifiée, soit une fois par expression <acronym class="acronym">SQL</acronym>.
   Les triggers <code class="command">UPDATE</code> peuvent en plus être
   configurées pour n'être déclenchés que si certaines colonnes sont
   mentionnées dans la clause <code class="literal">SET</code> de l'instruction
   <code class="command">UPDATE</code>.  Les triggers peuvent aussi se déclencher
   pour des instructions
   <code class="command">TRUNCATE</code>. Si un événement d'un trigger intervient, la
   fonction du trigger est appelée au moment approprié pour gérer
   l'événement.
  </p><p>
   Des triggers peuvent être définies sur des vues pour exécuter des opérations
   à la place des commandes <code class="command">INSERT</code>, <code class="command">UPDATE</code>
   ou <code class="command">DELETE</code>. Les triggers <code class="literal">INSTEAD OF</code>
   sont déclenchés une fois par ligne devant être modifiée dans la vue. C'est
   de la responsabilité de la fonction trigger de réaliser les modifications
   nécessaires pour que les tables de base sous-jacentes d'une vue et, si approprié,
   de renvoyer la ligne modifiée comme elle apparaîtra dans la vue. Les
   triggers sur les vues peuvent aussi être définis pour s'exécuter une
   fois par requête <acronym class="acronym">SQL</acronym> statement, avant ou après des
   opérations <code class="command">INSERT</code>, <code class="command">UPDATE</code> ou
   <code class="command">DELETE</code>. Néanmoins, de tels triggers sont déclenchés
   seulement s'il existe aussi un trigger <code class="literal">INSTEAD OF</code> sur
   la vue. Dans le cas contraire, toute requête ciblant la vue doit être
   réécrite en une requête affectant sa (ou ses) table(s) de base. Les
   triggers déclenchés seront ceux de(s) table(s) de base.
  </p><p>
   La fonction trigger doit être définie avant que le trigger lui-même
   puisse être créé. La fonction trigger doit être déclarée comme une
   fonction ne prenant aucun argument et retournant un type <code class="literal">trigger</code>
   (la fonction trigger reçoit ses entrées via une structure
   <code class="structname">TriggerData</code> passée spécifiquement, et non pas sous la forme
   d'arguments ordinaires de fonctions).
  </p><p>
   Une fois qu'une fonction trigger est créée, le trigger
   est créé avec <a class="xref" href="sql-createtrigger.html" title="CREATE TRIGGER"><span class="refentrytitle">CREATE TRIGGER</span></a>.
   La même fonction trigger est utilisable par plusieurs triggers.
  </p><p>
   <span class="productname">PostgreSQL</span> offre des triggers
   <em class="firstterm">par ligne</em> et <em class="firstterm">par instruction</em>. Avec un
   trigger en mode ligne, la fonction du
   trigger est appelée une fois pour chaque ligne affectée par
   l'instruction qui a lancé le trigger. Au contraire, un trigger en mode
   instruction n'est appelé qu'une seule fois lorsqu'une instruction appropriée
   est exécutée, quel que soit le nombre de lignes affectées par cette
   instruction. En particulier, une instruction n'affectant aucune ligne
   résultera toujours en l'exécution de tout trigger en mode instruction
   applicable. Ces deux types sont parfois appelés respectivement des
   <em class="firstterm">triggers niveau ligne</em> et des
   <em class="firstterm">triggers niveau instruction</em>.
   Les triggers sur <code class="command">TRUNCATE</code> peuvent seulement être définis
   au niveau instruction, et non pas au niveau ligne.
  </p><p>
   Les triggers sont aussi classifiées suivant qu'ils se déclenchent avant
   (<em class="firstterm">before</em>), après (<em class="firstterm">after</em>) ou
   à la place (<em class="firstterm">instead of</em>) de l'opération. Ils sont
   référencés respectivement comme des triggers <code class="literal">BEFORE</code>,
   <code class="literal">AFTER</code> et <code class="literal">INSTEAD OF</code>. Les triggers
   <code class="literal">BEFORE</code> au niveau requête se déclenchent avant que la
   requête ne commence quoi que ce soit alors que les triggers
   <code class="literal">AFTER</code> au niveau requête se déclenchent tout à la fin de
   la requête. Ces types de triggers peuvent être définis sur les tables,
   vues et tables externes. Les triggers <code class="literal">BEFORE</code> au niveau ligne se déclenchent
   immédiatement avant l'opération sur une ligne particulière alors que les
   triggers <code class="literal">AFTER</code> au niveau ligne se déclenchent à la fin
   de la requête (mais avant les triggers <code class="literal">AFTER</code> au niveau
   requête). Ces types de triggers peuvent seulement être définis sur les
   tables et sur les tables distantes, et non pas sur les vues. Les triggers
   <code class="literal">INSTEAD OF</code>
   peuvent seulement être définis sur des vues, et seulement au niveau ligne.
   Ils se déclenchent immédiatement pour chaque ligne de la vue identifiée
   comme nécessitant une action.
  </p><p>
   L'exécution d'un trigger <code class="literal">AFTER</code> peut être reporté à la fin
   de la transaction, plutôt qu'à la fin de la requête, s'il a été défini comme
   un <em class="firstterm">trigger de contrainte</em>. Dans tous les cas, un
   trigger est exécuté comme faisant partie de la même transaction que la
   requête qui l'a exécuté, donc si soit la requête soit le trigger renvoie une
   erreur, l'effet sera une annulation par ROLLBACK.
   De plus, le trigger s'exécutera toujours en tant que le rôle qui a déclenché
   l'événement du trigger, à moins que la fonction trigger soit marquée
   <code class="literal">SECURITY DEFINER</code>, auquel elle s'exécutera en tant que le
   propriétaire de la fonction.
  </p><p>
   Si un <code class="command">INSERT</code> contient une clause <code class="literal">ON CONFLICT DO
   UPDATE</code>, il est possible pour les triggers niveau ligne
   <code class="literal">BEFORE</code> <code class="command">INSERT</code> puis
   <code class="literal">BEFORE</code> <code class="command">UPDATE</code> d'être exécutés sur
   les lignes cibles. De telles interactions peuvent être complexes si les
   triggers ne sont pas idempotents parce que les modifications réalisées par
   les triggers <code class="literal">BEFORE</code> <code class="command">INSERT</code> seront
   vus par les triggers <code class="literal">BEFORE</code> <code class="command">UPDATE</code>,
   ceci inclut les modifications sur les colonnes
   <code class="varname">EXCLUDED</code>.
  </p><p>
   Notez que les triggers
   <code class="command">UPDATE</code> niveau instruction sont exécutés lorsque
   la clause <code class="literal">ON CONFLICT DO UPDATE</code> est spécifiée,
   quand bien même aucune ligne ne serait affectée par la commande
   <code class="command">UPDATE</code> (et même si la commande
   <code class="command">UPDATE</code> n'est pas exécutée). Une commande
   <code class="command">INSERT</code> avec une clause <code class="literal">ON CONFLICT DO
    UPDATE</code> exécutera d'abord les triggers niveau
   instruction <code class="literal">BEFORE</code> <code class="command">INSERT</code>,
   puis les triggers niveau instruction <code class="literal">BEFORE</code>
   <code class="command">UPDATE</code>, suivis par les triggers niveau
   instruction <code class="literal">AFTER</code> <code class="command">UPDATE</code>,
   puis finalement les triggers niveau instruction
   <code class="literal">AFTER</code> <code class="command">INSERT</code>.
  </p><p>
   Une instruction qui cible une table parente dans une hiérarchie d'héritage
   ou de partitionnement ne cause pas le déclenchement des triggers niveau
   instruction des tables enfants affectées ; seuls les triggers niveau
   instruction de la table parent sont déclenchés. Néanmoins, les triggers
   niveau ligne de toute table enfant affectée seront déclenchés.
  </p><p>
   Si un <code class="command">UPDATE</code> sur une table partitionnée implique le
   déplacement d'une ligne vers une autre partition, il sera réalisé comme un
   <code class="command">DELETE</code> de la partition originale, suivi d'un
   <code class="command">INSERT</code> dans la nouvelle partition. Dans ce cas, les
   triggers <code class="literal">BEFORE</code> <code class="command">UPDATE</code> niveau ligne
   et tous les triggers <code class="literal">BEFORE</code> <code class="command">DELETE</code>
   niveau ligne sont déclenchés sur la partition originale. Puis tous les
   triggers <code class="literal">BEFORE</code> <code class="command">INSERT</code> niveau ligne
   sont déclenchés sur la partition destination. La possibilité de résultats
   surprenants doit être considéré quand tous les triggers affectent la ligne
   déplacée. En ce qui concerne les triggers <code class="literal">AFTER ROW</code>,
   les triggers <code class="literal">AFTER</code> <code class="command">DELETE</code> et
   <code class="literal">AFTER</code> <code class="command">INSERT</code> sont appliqués mais les
   triggers <code class="literal">AFTER</code> <code class="command">UPDATE</code> ne le sont pas
   car <code class="command">UPDATE</code> a été convertis en un
   <code class="command">DELETE</code> et un <code class="command">INSERT</code>. Quant aux
   triggers niveau instruction, aucun des triggers <code class="command">DELETE</code>
   et <code class="command">INSERT</code> ne sont déclenchés, y compris en cas de
   déplacement de lignes. Seuls les triggers <code class="command">UPDATE</code>
   définis sur la table cible utilisée dans une instruction
   <code class="command">UPDATE</code> seront déclenchés.
  </p><p>
   Aucun trigger spécifique n'est défini pour <code class="command">MERGE</code>. À la
   place, des triggers niveau instruction ou niveau ligne sont déclenchés pour
   les instructions <code class="command">UPDATE</code>, <code class="command">DELETE</code> et
   <code class="command">INSERT</code> suivant l'action indiquée dans la requête
   <code class="command">MERGE</code> (pour les triggers niveau instruction) et suivant
   les actions réellement exécutées (pour les triggers niveau instruction).
  </p><p>
   Lors de l'exécution d'une commande <code class="command">MERGE</code>, les triggers
   <code class="literal">BEFORE</code> and <code class="literal">AFTER</code> au niveau instruction
   sont déclenchées pour les événements spécifiés dans les actions de la
   commande <code class="command">MERGE</code>, que l'action soit exécutée ou non au
   final. C'est identique à l'instruction <code class="command">UPDATE</code> qui ne met à
   jour aucune ligne, mais pour laquelle, néanmoins, les triggers niveau
   instruction ont été exécutés. Les triggers niveau ligne sont déclenchés
   uniquement quand une ligne est réellement mise à jour, insérée ou supprimée.
   Donc il est parfaitement normal que, bien que les triggers niveau instruction
   soient déclenchés pour certains types d'action, les triggers niveau ligne ne
   le soient pas pour les mêmes actions.
  </p><p>
   Les fonctions triggers appelées par des triggers niveau instruction
   devraient toujours renvoyer <code class="symbol">NULL</code>. Les fonctions triggers
   appelées par des triggers niveau ligne peuvent renvoyer une ligne de la
   table (une valeur de type <code class="structname">HeapTuple</code>) vers
   l'exécuteur appelant, s'ils le veulent. Un trigger niveau ligne exécuté
   avant une opération a les choix suivants :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Il peut retourner un pointeur <code class="symbol">NULL</code> pour sauter l'opération
      pour la ligne courante. Ceci donne comme instruction à l'exécuteur de ne pas exécuter
      l'opération niveau ligne qui a lancé le trigger (l'insertion, la
      modification ou la suppression d'une ligne particulière de la table).
     </p></li><li class="listitem"><p>
      Pour les triggers <code class="command">INSERT</code> et
      <code class="command">UPDATE</code> de niveau ligne uniquement, la valeur de retour devient la
      ligne qui sera insérée ou remplacera la ligne en cours de mise à jour.
      Ceci permet à la fonction trigger de modifier la ligne en cours
      d'insertion ou de mise à jour.
     </p></li></ul></div><p>


   Un trigger <code class="literal">BEFORE</code> niveau ligne qui ne serait pas conçu pour avoir l'un de
   ces comportements doit prendre garde à retourner la même ligne que celle
   qui lui a été passée comme nouvelle ligne (c'est-à-dire : pour des triggers
   <code class="command">INSERT</code> et <code class="command">UPDATE</code> : la nouvelle
   (<code class="varname">NEW</code>) ligne, et pour les triggers
   <code class="command">DELETE</code>) : l'ancienne
   (<code class="varname">OLD</code>) ligne .
  </p><p>
   Un trigger <code class="literal">INSTEAD OF</code> niveau ligne devrait renvoyer
   soit <code class="symbol">NULL</code> pour indiquer qu'il n'a pas modifié de données
   des tables de base sous-jacentes de la vue, soit la ligne de la vue qui lui
   a été passé (la ligne <code class="varname">NEW</code> pour les opérations
   <code class="command">INSERT</code> et <code class="command">UPDATE</code>, ou la ligne
   <code class="varname">OLD</code> pour l'opération <code class="command">DELETE</code>). Une
   valeur de retour différent de NULL est utilisée comme signal indiquant que
   le trigger a réalisé les modifications de données nécessaires dans la vue.
   Ceci causera l'incrémentation du nombre de lignes affectées par la commande.
   Pour les opérations <code class="command">INSERT</code> et <code class="command">UPDATE</code>
   seulement,
   le trigger peut modifier la ligne <code class="varname">NEW</code> avant de la
   renvoyer. Ceci modifiera les données renvoyées par <code class="command">INSERT
    RETURNING</code> ou <code class="command">UPDATE RETURNING</code>, et est utile
   quand la vue n'affichera pas exactement les données fournies.
  </p><p>
   La valeur de retour est ignorée pour les triggers niveau ligne lancés
   après une opération. Ils peuvent donc renvoyer la valeur
   <code class="symbol">NULL</code>.
  </p><p>
   Certaines considérations s'appliquent pour les colonnes générées.
   <a id="id-1.8.4.5.19.1" class="indexterm"></a> Les colonnes générées sont calculées après
   les triggers <code class="literal">BEFORE</code> et avant les triggers
   <code class="literal">AFTER</code>. De ce fait, la valeur générée peut être inspectée
   dans les triggers <code class="literal">AFTER</code>. Dans les triggers
   <code class="literal">BEFORE</code>, la ligne <code class="literal">OLD</code> contient l'ancienne
   valeur générée, comme on pourrait s'y attendre, mais la ligne
   <code class="literal">NEW</code> ne contient pas encore la nouvelle valeur générée et ne
   doit pas être accédée. Dans l'interface en langage C, le contenu de la colonne
   est non défini à ce moment ; un langage de programmation de plus haut
   niveau doit empêcher l'accès à une colonne générée dans la ligne
   <code class="literal">NEW</code> pour un trigger <code class="literal">BEFORE</code>. Les
   modifications de la valeur d'une colonne générée dans un trigger
   <code class="literal">BEFORE</code> sont ignorées et seront écrasées. Les colonnes
   virtuelles générées ne sont jamais calculées lors du déclenchement d'un
   trigger. Dans le langage C, leur contenu est indéfini dans une fonction
   trigger. Les langages de programmation de plus haut niveau devraient empêcher
   l'accès aux colonne virtuelles générés lors de l'exécution.
  </p><p>
   Si plus d'un trigger est défini pour le même événement sur la même
   relation, les triggers seront lancés dans l'ordre alphabétique de leur
   nom. Dans le cas de triggers <code class="literal">BEFORE</code> et
   <code class="literal">INSTEAD OF</code>, la ligne
   renvoyée par chaque trigger, qui a éventuellement été modifiée, devient l'argument du
   prochain trigger. Si un des triggers <code class="literal">BEFORE</code> ou
   <code class="literal">INSTEAD OF</code> renvoie un pointeur
   <code class="symbol">NULL</code>, l'opération est abandonnée pour cette ligne et les
   triggers suivants ne sont pas lancés (pour cette ligne).
  </p><p>
   Une définition de trigger peut aussi spécifier une condition booléenne
   <code class="literal">WHEN</code> qui sera testée pour savoir si le trigger doit
   bien être déclenché. Dans les triggers de niveau ligne, la condition
   <code class="literal">WHEN</code> peut examiner l'ancienne et la nouvelle valeur
   des colonnes de la ligne. (les triggers de niveau instruction peuvent
   aussi avoir des conditions <code class="literal">WHEN</code> mais cette fonctionnalité
   est moins intéressante pour elles). Dans un trigger
   <em class="firstterm">avant</em>, la condition <code class="literal">WHEN</code> est
   évaluée juste avant l'exécution de la fonction, donc l'utilisation de
   <code class="literal">WHEN</code> n'est pas réellement différente du test de la même
   condition au début de la fonction trigger. Néanmoins, dans un tigger
   <code class="literal">AFTER</code>, la condition <code class="literal">WHEN</code> est
   évaluée juste avant la mise à jour de la ligne et détermine si un événement
   va déclencher le trigger à la fin de l'instruction. Donc, quand la
   condition <code class="literal">WHEN</code> d'un trigger <code class="literal">AFTER</code>
   ne renvoie pas true, il n'est pas nécessaire de mettre en queue un
   événement ou de récupérer de nouveau la ligne à la fin de l'instruction.
   Ceci permet une amélioration conséquente des performances pour les
   instructions qui modifient un grand nombre de lignes si le trigger a
   seulement besoin d'être exécuté que sur quelques lignes. Les triggers
   <code class="literal">INSTEAD OF</code> n'acceptent pas les conditions
   <code class="literal">WHEN</code>.
  </p><p>
   Les triggers <code class="literal">BEFORE</code> en mode ligne sont typiquement utilisés pour
   vérifier ou modifier les données qui seront insérées ou mises à jour. Par
   exemple, un trigger <code class="literal">BEFORE</code> pourrait être utilisé pour insérer l'heure
   actuelle dans une colonne de type <code class="type">timestamp</code> ou pour vérifier que deux
   éléments d'une ligne sont cohérents. Les triggers <code class="literal">AFTER</code> en mode ligne
   sont pour la plupart utilisés pour propager des mises à jour vers d'autres
   tables ou pour réaliser des tests de cohérence avec d'autres tables. La
   raison de cette division du travail est qu'un trigger <code class="literal">AFTER</code> peut être
   certain qu'il voit la valeur finale de la ligne alors qu'un trigger
   <code class="literal">BEFORE</code> ne l'est pas ; il pourrait exister d'autres triggers <code class="literal">BEFORE</code>
   qui seront exécutés après lui. Si vous n'avez aucune raison spéciale pour le
   moment du déclenchement, le cas <code class="literal">BEFORE</code> est plus efficace car l'information
   sur l'opération n'a pas besoin d'être sauvegardée jusqu'à la fin du
   traitement.
  </p><p>
   Si une fonction trigger exécute des commandes SQL,
   alors ces commandes peuvent lancer à leur tour des triggers. On appelle ceci un
   trigger en cascade. Il n'y a pas de limitation directe du nombre de
   niveaux de cascade. Il est possible que les cascades causent un appel
   récursif du même trigger ; par exemple, un trigger
   <code class="command">INSERT</code> pourrait exécuter une commande qui insère une
   ligne supplémentaire dans la même table, entraînant un nouveau lancement du
   trigger <code class="command">INSERT</code>. Il est de la responsabilité du
   programmeur d'éviter les récursions infinies dans de tels scénarios.
  </p><p>
   Si une clé étrangère indique des actions référentielles (autrement dit,
   des mises à jour ou des suppressions en cascade), ces actions seront
   réalisées via des commandes SQL ordinaires <code class="command">UPDATE</code> et
   <code class="command">DELETE</code>
   sur la table référençante. En particulier, tout trigger qui existe sur la
   table référençante sera déclenché pour ces modifications. Si un trigger
   modifie ou bloque l'effet d'une de ces commandes, le résultat final
   pourrait casser l'intégrité référentielle. C'est de la responsabilité
   du développeur du trigger d'éviter cela.
  </p><a id="id-1.8.4.5.25" class="indexterm"></a><p>
   Quand un trigger est défini, des arguments peuvent être spécifiés pour
   lui. L'objectif de l'inclusion d'arguments dans la définition du
   trigger est de permettre à différents triggers ayant des exigences
   similaires d'appeler la même fonction. Par exemple, il pourrait y avoir une
   fonction trigger généralisée qui prend comme arguments deux noms de
   colonnes et place l'utilisateur courant dans l'une et un horodatage dans
   l'autre. Correctement écrit, cette fonction trigger serait indépendante
   de la table particulière sur laquelle il se déclenche. Ainsi, la même
   fonction pourrait être utilisée pour des événements
   <code class="command">INSERT</code> sur n'importe quelle table ayant des colonnes
   adéquates, pour automatiquement suivre les créations d'enregistrements dans
   une table de transactions par exemple. Elle pourrait aussi être utilisée
   pour suivre les dernières mises à jour si elle est définie comme un
   trigger <code class="command">UPDATE</code>.
  </p><p>
   Chaque langage de programmation supportant les triggers à sa propre
   méthode pour rendre les données en entrée disponible à la fonction du
   trigger. Cette donnée en entrée inclut le type d'événement du
   trigger (c'est-à-dire <code class="command">INSERT</code> ou
   <code class="command">UPDATE</code>) ainsi que tous les arguments listés dans
   <code class="command">CREATE TRIGGER</code>. Pour un trigger niveau ligne, la donnée en
   entrée inclut aussi la ligne <code class="varname">NEW</code> pour les triggers
   <code class="command">INSERT</code> et <code class="command">UPDATE</code> et/ou la ligne
   <code class="varname">OLD</code> pour les triggers <code class="command">UPDATE</code> et
   <code class="command">DELETE</code>.
  </p><p>
   Par défaut, les triggers niveau instruction n'ont aucun moyen d'examiner le
   ou les lignes individuelles modifiées par la requête. Mais un trigger
   <code class="literal">AFTER STATEMENT</code> peut demander que des <em class="firstterm">tables
    de transition</em> soient créées pour rendre disponible les
   ensembles de lignes affectées au trigger. <code class="literal">AFTER ROW</code> peut
   aussi demander les tables de transactions, pour accéder au changement
   global dans la table, ainsi qu'au changement de lignes individuelles pour
   lesquels ils ont été déclenchés. La méthode d'examen des tables de
   transition dépend là-aussi du langage de programmation utilisé mais
   l'approche typique est de transformer les tables de transition en tables
   temporaires en lecture seule pouvant être accédées par des commandes SQL
   lancées par la fonction trigger.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="triggers.html" title="Chapitre 37. Triggers (triggers)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 37. Triggers (triggers)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="triggers.html" title="Chapitre 37. Triggers (triggers)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/trigger-definition.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="trigger-datachanges.html" title="37.2. Visibilité des modifications des données">37.2. Visibilité des modifications des données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/trigger-definition.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/trigger.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
