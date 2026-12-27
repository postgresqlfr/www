---
title: "38.2. Écrire des fonctions trigger sur événement en C"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="event-triggers.html">Triggers sur événement</a></span> » <span class="breadcrumb-node">Écrire des fonctions trigger sur événement en C</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/event-trigger-interface.html">17</a> / <a href="../16/event-trigger-interface.html">16</a> / <a href="../15/event-trigger-interface.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="event-trigger-definition.html" title="38.1. Aperçu du fonctionnement des triggers sur événement">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="event-triggers.html" title="Chapitre 38. Triggers sur événement">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="event-trigger-example.html" title="38.3. Un exemple complet de trigger sur événement">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">38.1. Aperçu du fonctionnement des triggers sur événement </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.3. Un exemple complet de trigger sur événement</td></tr></table></div></div>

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
  </p></div>
