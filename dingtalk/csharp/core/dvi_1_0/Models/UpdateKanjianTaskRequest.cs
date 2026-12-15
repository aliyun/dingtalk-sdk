// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class UpdateKanjianTaskRequest : TeaModel {
        [NameInMap("adminUserIds")]
        [Validation(Required=false)]
        public List<string> AdminUserIds { get; set; }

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
        /// <para>daily-check-v2</para>
        /// </summary>
        [NameInMap("name")]
        [Validation(Required=false)]
        public string Name { get; set; }

        /// <summary>
        /// <b>Example:</b>
        /// <para>&quot;operatorUserId&quot;: &quot;manager1234&quot;,</para>
        /// </summary>
        [NameInMap("operatorUserId")]
        [Validation(Required=false)]
        public string OperatorUserId { get; set; }

        /// <summary>
        /// <b>Example:</b>
        /// <para>summarize issues</para>
        /// </summary>
        [NameInMap("reportContent")]
        [Validation(Required=false)]
        public string ReportContent { get; set; }

        [NameInMap("reportFields")]
        [Validation(Required=false)]
        public List<UpdateKanjianTaskRequestReportFields> ReportFields { get; set; }
        public class UpdateKanjianTaskRequestReportFields : TeaModel {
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
            public List<UpdateKanjianTaskRequestReportFieldsOptions> Options { get; set; }
            public class UpdateKanjianTaskRequestReportFieldsOptions : TeaModel {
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

        [NameInMap("subTasks")]
        [Validation(Required=false)]
        public List<UpdateKanjianTaskRequestSubTasks> SubTasks { get; set; }
        public class UpdateKanjianTaskRequestSubTasks : TeaModel {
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

            /// <summary>
            /// <b>Example:</b>
            /// <para>item0001</para>
            /// </summary>
            [NameInMap("taskId")]
            [Validation(Required=false)]
            public string TaskId { get; set; }

        }

        /// <summary>
        /// <b>Example:</b>
        /// <para>task0001</para>
        /// </summary>
        [NameInMap("taskId")]
        [Validation(Required=false)]
        public string TaskId { get; set; }

    }

}
