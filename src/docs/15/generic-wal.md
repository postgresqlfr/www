---
title: "Chapitre 65. Enregistrements génériques des journaux de transactions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Enregistrements génériques des journaux de transactions</span><div class="supported-versions">Supported Versions: <a href="../18/generic-wal.html">18</a> / <a href="../17/generic-wal.html">17</a> / <a href="../16/generic-wal.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="index-cost-estimation.html" title="64.6. Fonctions d&#x27;estimation des coûts d&#x27;index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 64.6. Fonctions d&#x27;estimation des coûts d&#x27;index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="internals.html" title="Partie VII. Internes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/generic-wal.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="custom-rmgr.html" title="Chapitre 66. Gestionnaires de ressources WAL personnalisées">Chapitre 66. Gestionnaires de ressources WAL personnalisées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## Chapitre 65\. Enregistrements génériques des journaux de transactions { id="GENERIC-WAL" }

<div class="pgContent"><p>
  Bien que tous les modules internes traçant dans les journaux de
  transactions ont leur propre type d'enregistrements WAL, il existe aussi un
  type d'enregistrement générique. Ce type d'enregistrement décrit les
  modifications de pages d'une façon générique. Ceci est utile pour les
  extensions fournissant des méthodes d'accès personnalisés.
 </p><p>
  En comparaison avec les <a class="link" href="custom-rmgr.html" title="Chapitre 66. Gestionnaires de ressources WAL personnalisées">gestionnaires de
  ressources WAL personnalisées</a>, un WAL générique est plus simple à
  implémenter pour une extension et ne nécessite pas que la bibliothèque de
  l'extension soit chargée pour être applicable aux enregistrements.
 </p><div class="note"><h3 class="title">Note</h3><p>
   Les enregistrements WAL génériques sont ignorés lors du <a class="link" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)">décodage logique</a>. Si le décodage logique est
   requis pour votre extension, pensez à un gestionnaire de ressources WAL
   personnalisées.
  </p></div><p>
  L'API de construction des enregistrements génériques pour les journaux de
  transactions est définie dans <code class="filename">access/generic_xlog.h</code> et
  implémentée dans <code class="filename">access/transam/generic_xlog.c</code>.
 </p><p>
  Pour réaliser une mise à jour de données tracée dans les journaux de
  transactions en utilisant le système d'enregistrement générique, suivez ces
  étapes :

  </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
     <code class="function">state = GenericXLogStart(relation)</code>  --  lance la
     construction d'un enregistrement générique pour la relation spécifiée.
    </p></li><li class="listitem"><p>
     <code class="function">page = GenericXLogRegisterBuffer(state, buffer,
      flags)</code>  --  enregistre un tampon à modifier dans
     l'enregistrement générique actuel du journal de transactions. Cette
     fonction renvoie un pointeur vers une copie temporaire de la page du
     tampon, où les modifications doivent survenir. (Ne modifiez pas le
     contenu du tampon.) Le troisième argument est un masque de bits pour les
     drapeaux applicables à l'opération. Actuellement, le seul drapeau
     disponible est <code class="literal">GENERIC_XLOG_FULL_IMAGE</code>, qui indique
     qu'une image d'une page complète doit être incluse dans l'enregistrement
     WAL, plutôt qu'un delta. Typiquement, ce drapeau doit être configuré si
     le bloc est nouveau ou s'il a été complètement réécrit.
     <code class="function">GenericXLogRegisterBuffer</code> peut être répété si
     l'action tracée doit modifier plusieurs blocs.
    </p></li><li class="listitem"><p>
     Réalisez des modifications à l'image des pages obtenue à l'étape
     précédente.
    </p></li><li class="listitem"><p>
     <code class="function">GenericXLogFinish(state)</code>  --  applique les
     modifications aux tampons et émet l'enregistrement générique.
    </p></li></ol></div><p>
 </p><p>
  La construction d'enregistrements de journaux de transactions peut être
  annulée entre n'importe laquelle des étapes ci-dessus en appelant la
  fonction <code class="function">GenericXLogAbort(state)</code>. Ceci annulera toutes
  les modifications aux copies d'image de bloc.
 </p><p>
  Merci de noter les points suivants lors de l'utilisation de la
  fonctionnalité d'enregistrements génériques pour les journaux de
  transactions :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Aucune modification directe des tampons n'est autorisée !  Toutes
     les modifications doivent se faire dans les copies récupérées de
     <code class="function">GenericXLogRegisterBuffer()</code>. Autrement dit, le code
     réalisant les enregistrements génériques ne doit jamais appeler lui-même
     <code class="function">BufferGetPage()</code>. Néanmoins, il est de la
     responsabilité de l'appelant du bloquer/débloquer et de
     verrouiller/déverrouiller les tampons au bon moment. Un verrou exclusif
     doit être obtenu et conservé pour chaque tampon cible avant l'appel à
     <code class="function">GenericXLogRegisterBuffer()</code> et jusqu'à l'appel à
     <code class="function">GenericXLogFinish()</code>.
    </p></li><li class="listitem"><p>
     Les enregistrements de tampons (étape 2) et les modifications des images
     de page (étape 3) peuvent être librement mélangés. Les deux étapes
     peuvent donc être répétées dans n'importe quelle séquence. Gardez en
     tête que les tampons doivent être enregistrés dans le même ordre que
     l'obtention des verrous lors de leur rejeu.
    </p></li><li class="listitem"><p>
     Le nombre maximum de tampons qui peut être enregistré pour un
     enregistrement générique dépend de la constante
     <code class="literal">MAX_GENERIC_XLOG_PAGES</code>. Une erreur est renvoyée si
     cette limite est dépassée.
    </p></li><li class="listitem"><p>
     Un enregistrement générique suppose que les blocs à modifier aient un
     schéma standard et, en particulier, qu'il n'y ait pas de données utiles
     entre <code class="structfield">pd_lower</code> et
     <code class="structfield">pd_upper</code>.
    </p></li><li class="listitem"><p>
     Comme vous modifiez des copies de pages de tampon,
     <code class="function">GenericXLogStart()</code> ne commence pas une section
     critique. De ce fait, vous pouvez faire de l'allocation mémoire de façon
     sûre, en renvoyant des erreurs le cas échéant, entre
     <code class="function">GenericXLogStart()</code> et
     <code class="function">GenericXLogFinish()</code>. La seule section réellement
     critique se trouve dans <code class="function">GenericXLogFinish()</code>. Il
     n'est pas non plus nécessaire de s'inquiéter lors de l'appel de
     <code class="function">GenericXLogAbort()</code> pendant une sortie en erreur.
    </p></li><li class="listitem"><p>
     <code class="function">GenericXLogFinish()</code> fait attention à marquer les
     tampons comme modifiés et à configurer leur LSN. Vous n'avez pas besoin
     de le faire explicitement.
    </p></li><li class="listitem"><p>
     Pour les relations non journalisées, tout fonctionne de la même façon
     sauf qu'aucun enregistrement n'est réellement émis. De ce fait, vous
     n'avez pas besoin de faire une quelconque vérification explicite pour
     les relations non journalisées.
    </p></li><li class="listitem"><p>
     La fonction de rejeu des enregistrements génériques acquiert des verrous
     exclusifs sur les tampons dans le même ordre qu'ils ont été enregistrés.
     Après l'exécution du rejeu, les verrous sont relâchés dans le même
     ordre.
    </p></li><li class="listitem"><p>
     Si <code class="literal">GENERIC_XLOG_FULL_IMAGE</code> n'est pas spécifié pour un
     tampon enregistré, l'enregistrement générique contient un delta entre
     les anciennes et les nouvelles images. Ce delta est basé sur une comparaison
     octet par octet. Ceci n'est pas spécialement compact dans le cas d'un
     déplacement de données dans une page, et pourrait être amélioré dans le
     futur.
    </p></li></ul></div><p>
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="index-cost-estimation.html" title="64.6. Fonctions d&#x27;estimation des coûts d&#x27;index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 64.6. Fonctions d&#x27;estimation des coûts d&#x27;index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="internals.html" title="Partie VII. Internes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/generic-wal.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="custom-rmgr.html" title="Chapitre 66. Gestionnaires de ressources WAL personnalisées">Chapitre 66. Gestionnaires de ressources WAL personnalisées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/generic-wal.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/generic-wal.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
