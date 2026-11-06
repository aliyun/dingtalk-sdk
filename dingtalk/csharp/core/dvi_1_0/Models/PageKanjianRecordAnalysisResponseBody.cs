// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class PageKanjianRecordAnalysisResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public PageKanjianRecordAnalysisResponseBodyResult Result { get; set; }
        public class PageKanjianRecordAnalysisResponseBodyResult : TeaModel {
            [NameInMap("details")]
            [Validation(Required=false)]
            public List<PageKanjianRecordAnalysisResponseBodyResultDetails> Details { get; set; }
            public class PageKanjianRecordAnalysisResponseBodyResultDetails : TeaModel {
                [NameInMap("items")]
                [Validation(Required=false)]
                public List<PageKanjianRecordAnalysisResponseBodyResultDetailsItems> Items { get; set; }
                public class PageKanjianRecordAnalysisResponseBodyResultDetailsItems : TeaModel {
                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>shelf ok</para>
                    /// </summary>
                    [NameInMap("asrText")]
                    [Validation(Required=false)]
                    public string AsrText { get; set; }

                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>shelf is tidy</para>
                    /// </summary>
                    [NameInMap("description")]
                    [Validation(Required=false)]
                    public string Description { get; set; }

                    [NameInMap("keyFrames")]
                    [Validation(Required=false)]
                    public List<string> KeyFrames { get; set; }

                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>item0001</para>
                    /// </summary>
                    [NameInMap("name")]
                    [Validation(Required=false)]
                    public string Name { get; set; }

                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>true</para>
                    /// </summary>
                    [NameInMap("result")]
                    [Validation(Required=false)]
                    public string Result { get; set; }

                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>shelf-check</para>
                    /// </summary>
                    [NameInMap("taskName")]
                    [Validation(Required=false)]
                    public string TaskName { get; set; }

                }

                /// <summary>
                /// <b>Example:</b>
                /// <para>12000</para>
                /// </summary>
                [NameInMap("timestampMs")]
                [Validation(Required=false)]
                public long? TimestampMs { get; set; }

            }

            /// <summary>
            /// <b>Example:</b>
            /// <para>exec0001</para>
            /// </summary>
            [NameInMap("executionId")]
            [Validation(Required=false)]
            public string ExecutionId { get; set; }

            [NameInMap("hasMore")]
            [Validation(Required=false)]
            public bool? HasMore { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>cGc6bzE</para>
            /// </summary>
            [NameInMap("nextCursor")]
            [Validation(Required=false)]
            public string NextCursor { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>record0001</para>
            /// </summary>
            [NameInMap("recordId")]
            [Validation(Required=false)]
            public string RecordId { get; set; }

        }

    }

}
