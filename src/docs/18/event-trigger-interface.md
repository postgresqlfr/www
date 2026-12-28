---
title: "38.2. Écrire des fonctions trigger sur événement en C"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="event-triggers.html">Triggers sur événement</a></span> » <span class="breadcrumb-node">Écrire des fonctions trigger sur événement en C</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/event-trigger-interface.html">17</a> / <a href="../16/event-trigger-interface.html">16</a> / <a href="../15/event-trigger-interface.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="event-trigger-definition.html" title="38.1. Aperçu du fonctionnement des triggers sur événement"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.1. Aperçu du fonctionnement des triggers sur événement</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="event-triggers.html" title="Chapitre 38. Triggers sur événement"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/event-trigger-interface.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="event-trigger-example.html" title="38.3. Un exemple complet de trigger sur événement">38.3. Un exemple complet de trigger sur événement <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 38\.2\. Écrire des fonctions trigger sur événement en C { id="EVENT-TRIGGER-INTERFACE" }

<div class="pgContent"><a id="id-1.8.5.6.2" class="indexterm"></a><p>
   Cette section décrit les détails bas niveau de l'interface pour une fonction
   trigger sur événement bas niveau. Ces informations sont seulement nécessaires
   si vous écrivez des fonctions triggers sur événement en C. Si vous utilisez
   un langage de plus haut niveau, ces détails sont gérés pour vous. Dans la
   plupart des cas, vous devriez songer sérieusement à utiliser un langage
   procédural avant d'écrire vos triggers sur événement en C. La documentation
   de chaque langage procédurale explique comment écrire un trigger sur événement
   dans ce langage.
  </p><p>
   Les fonctions de trigger sur événement doivent utiliser l'interface du
   gestionnaire de fonctions <span class="quote">« <span class="quote">version 1</span> »</span>.
  </p><p>
   Quand une fonction est appelée par le gestionnaire de triggers sur événement,
   elle ne reçoit aucun argument normal mais un pointeur <span class="quote">« <span class="quote">context</span> »</span>
   lui est fourni. Il pointe vers une structure de type
   <code class="structname">EventTriggerData</code>. Les fonctions C peuvent vérifier
   si elles ont été appelées par le gestionnaire de triggers sur événement en
   exécutant la macro :
   </p><pre class="programlisting">
CALLED_AS_EVENT_TRIGGER(fcinfo)
   </pre><p>
   qui vaut en fait :
   </p><pre class="programlisting">
((fcinfo)-&gt;context != NULL &amp;&amp; IsA((fcinfo)-&gt;context, EventTriggerData))
   </pre><p>
   Si cela renvoie la valeur true, alors il est possible de convertir
   <code class="literal">fcinfo-&gt;context</code> vers le type <code class="literal">EventTriggerData
    *</code> et d'utiliser la structure pointée
   <code class="structname">EventTriggerData</code>. La fonction ne doit
   <span class="emphasis"><em>pas</em></span> modifier la structure
   <code class="structname">EventTriggerData</code> ou toute donnée qu'elle fournit.
  </p><p>
   <code class="structname">struct EventTriggerData</code> est défini dans
   <code class="filename">commands/event_trigger.h</code> :

   </p><pre class="programlisting">
typedef struct EventTriggerData
{
    NodeTag     type;
    const char *event;      /* event name */
    Node       *parsetree;  /* parse tree */
    CommandTag  tag;        /* command tag */
} EventTriggerData;
   </pre><p>

   dont les membres sont définis ainsi :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="structfield">type</code></span></dt><dd><p>
       Always <code class="literal">T_EventTriggerData</code>.
      </p></dd><dt><span class="term"><code class="structfield">event</code></span></dt><dd><p>
       Décrit l'événement pour lequel la fonction a été appelée. Ce sera soit
       <code class="literal">login</code>, <code class="literal">"ddl_command_start"</code>, soit
       <code class="literal">"ddl_command_end"</code>,
       soit <code class="literal">"sql_drop"</code>, soit <code class="literal">"table_rewrite"</code>.
       Voir <a class="xref" href="event-trigger-definition.html" title="38.1. Aperçu du fonctionnement des triggers sur événement">Section 38.1</a> pour la signification de
       ces événements.
      </p></dd><dt><span class="term"><code class="structfield">parsetree</code></span></dt><dd><p>
       Un pointeur vers l'arbre d'analyse de la commande. Vérifiez le code
       source de PostgreSQL pour les détails. La structure de l'arbre d'analyse
       est sujet à modification sans notification.
      </p></dd><dt><span class="term"><code class="structfield">tag</code></span></dt><dd><p>
       La balise de la commande associée avec l'événement pour lequel le trigger
       sur événement est exécuté, par exemple <code class="literal">"CREATE FUNCTION"</code>.
      </p></dd></dl></div><p>
  </p><p>
   Une fonction trigger sur événement doit renvoyer un pointeur
   <code class="symbol">NULL</code> (et <span class="emphasis"><em>pas</em></span> une valeur SQL NULL,
   autrement dit ne pas configurer <em class="parameter"><code>isNull</code></em> à true).
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="event-trigger-definition.html" title="38.1. Aperçu du fonctionnement des triggers sur événement"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.1. Aperçu du fonctionnement des triggers sur événement</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="event-triggers.html" title="Chapitre 38. Triggers sur événement"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/event-trigger-interface.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="event-trigger-example.html" title="38.3. Un exemple complet de trigger sur événement">38.3. Un exemple complet de trigger sur événement <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/event-trigger-interface.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/event-trigger.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
