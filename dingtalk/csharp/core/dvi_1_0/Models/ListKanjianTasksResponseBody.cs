// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class ListKanjianTasksResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public ListKanjianTasksResponseBodyResult Result { get; set; }
        public class ListKanjianTasksResponseBodyResult : TeaModel {
            [NameInMap("hasMore")]
            [Validation(Required=false)]
            public bool? HasMore { get; set; }

            [NameInMap("items")]
            [Validation(Required=false)]
            public List<ListKanjianTasksResponseBodyResultItems> Items { get; set; }
            public class ListKanjianTasksResponseBodyResultItems : TeaModel {
                [NameInMap("adminUserIds")]
                [Validation(Required=false)]
                public List<string> AdminUserIds { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>manager1234</para>
                /// </summary>
                [NameInMap("creatorUserId")]
                [Validation(Required=false)]
                public string CreatorUserId { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>check shelf and price tags</para>
                /// </summary>
                [NameInMap("description")]
                [Validation(Required=false)]
                public string Description { get; set; }

                [NameInMap("executorUserIds")]
                [Validation(Required=false)]
                public List<string> ExecutorUserIds { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>1760000000000</para>
                /// </summary>
                [NameInMap("gmtCreation")]
                [Validation(Required=false)]
                public long? GmtCreation { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>1760000060000</para>
                /// </summary>
                [NameInMap("gmtModification")]
                [Validation(Required=false)]
                public long? GmtModification { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>daily-check</para>
                /// </summary>
                [NameInMap("name")]
                [Validation(Required=false)]
                public string Name { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>summarize issues</para>
                /// </summary>
                [NameInMap("reportContent")]
                [Validation(Required=false)]
                public string ReportContent { get; set; }

                [NameInMap("reportFields")]
                [Validation(Required=false)]
                public List<ListKanjianTasksResponseBodyResultItemsReportFields> ReportFields { get; set; }
                public class ListKanjianTasksResponseBodyResultItemsReportFields : TeaModel {
                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>f2</para>
                    /// </summary>
                    [NameInMap("id")]
                    [Validation(Required=false)]
                    public string Id { get; set; }

                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>迎宾情况</para>
                    /// </summary>
                    [NameInMap("label")]
                    [Validation(Required=false)]
                    public string Label { get; set; }

                    [NameInMap("listVisible")]
                    [Validation(Required=false)]
                    public bool? ListVisible { get; set; }

                    [NameInMap("options")]
                    [Validation(Required=false)]
                    public List<ListKanjianTasksResponseBodyResultItemsReportFieldsOptions> Options { get; set; }
                    public class ListKanjianTasksResponseBodyResultItemsReportFieldsOptions : TeaModel {
                        /// <summary>
                        /// <b>Example:</b>
                        /// <para>每位顾客进店都有打招呼</para>
                        /// </summary>
                        [NameInMap("description")]
                        [Validation(Required=false)]
                        public string Description { get; set; }

                        /// <summary>
                        /// <b>Example:</b>
                        /// <para>已迎宾</para>
                        /// </summary>
                        [NameInMap("name")]
                        [Validation(Required=false)]
                        public string Name { get; set; }

                    }

                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>是否对每位进店顾客打招呼</para>
                    /// </summary>
                    [NameInMap("requirement")]
                    [Validation(Required=false)]
                    public string Requirement { get; set; }

                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>single_select</para>
                    /// </summary>
                    [NameInMap("type")]
                    [Validation(Required=false)]
                    public string Type { get; set; }

                }

                /// <summary>
                /// <b>Example:</b>
                /// <para>RUNNING</para>
                /// </summary>
                [NameInMap("status")]
                [Validation(Required=false)]
                public string Status { get; set; }

                [NameInMap("subTasks")]
                [Validation(Required=false)]
                public List<ListKanjianTasksResponseBodyResultItemsSubTasks> SubTasks { get; set; }
                public class ListKanjianTasksResponseBodyResultItemsSubTasks : TeaModel {
                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>is the shelf tidy</para>
                    /// </summary>
                    [NameInMap("instruction")]
                    [Validation(Required=false)]
                    public string Instruction { get; set; }

                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>shelf-check</para>
                    /// </summary>
                    [NameInMap("name")]
                    [Validation(Required=false)]
                    public string Name { get; set; }

                    [NameInMap("options")]
                    [Validation(Required=false)]
                    public List<string> Options { get; set; }

                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>item0001</para>
                    /// </summary>
                    [NameInMap("taskId")]
                    [Validation(Required=false)]
                    public string TaskId { get; set; }

                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>judge</para>
                    /// </summary>
                    [NameInMap("type")]
                    [Validation(Required=false)]
                    public string Type { get; set; }

                }

                /// <summary>
                /// <b>Example:</b>
                /// <para>task0001</para>
                /// </summary>
                [NameInMap("taskId")]
                [Validation(Required=false)]
                public string TaskId { get; set; }

            }

            /// <summary>
            /// <b>Example:</b>
            /// <para>aWQ6MTAw</para>
            /// </summary>
            [NameInMap("nextCursor")]
            [Validation(Required=false)]
            public string NextCursor { get; set; }

        }

    }

}
