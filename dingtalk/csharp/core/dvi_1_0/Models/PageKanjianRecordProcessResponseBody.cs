// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class PageKanjianRecordProcessResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public PageKanjianRecordProcessResponseBodyResult Result { get; set; }
        public class PageKanjianRecordProcessResponseBodyResult : TeaModel {
            [NameInMap("events")]
            [Validation(Required=false)]
            public List<PageKanjianRecordProcessResponseBodyResultEvents> Events { get; set; }
            public class PageKanjianRecordProcessResponseBodyResultEvents : TeaModel {
                /// <summary>
                /// <b>Example:</b>
                /// <para>normal</para>
                /// </summary>
                [NameInMap("attentionPriority")]
                [Validation(Required=false)]
                public string AttentionPriority { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>entrance</para>
                /// </summary>
                [NameInMap("chapterTitle")]
                [Validation(Required=false)]
                public string ChapterTitle { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>shelf is tidy</para>
                /// </summary>
                [NameInMap("description")]
                [Validation(Required=false)]
                public string Description { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>event0001</para>
                /// </summary>
                [NameInMap("eventId")]
                [Validation(Required=false)]
                public string EventId { get; set; }

                [NameInMap("images")]
                [Validation(Required=false)]
                public List<PageKanjianRecordProcessResponseBodyResultEventsImages> Images { get; set; }
                public class PageKanjianRecordProcessResponseBodyResultEventsImages : TeaModel {
                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>12000</para>
                    /// </summary>
                    [NameInMap("timestamp")]
                    [Validation(Required=false)]
                    public long? Timestamp { get; set; }

                    /// <summary>
                    /// <b>Example:</b>
                    /// <para><a href="https://example.com/frame.jpg">https://example.com/frame.jpg</a></para>
                    /// </summary>
                    [NameInMap("url")]
                    [Validation(Required=false)]
                    public string Url { get; set; }

                }

                /// <summary>
                /// <b>Example:</b>
                /// <para>12000</para>
                /// </summary>
                [NameInMap("keyFrameMs")]
                [Validation(Required=false)]
                public long? KeyFrameMs { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>segment0001</para>
                /// </summary>
                [NameInMap("parentSegmentId")]
                [Validation(Required=false)]
                public string ParentSegmentId { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>shelf</para>
                /// </summary>
                [NameInMap("subjectLabel")]
                [Validation(Required=false)]
                public string SubjectLabel { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>15000</para>
                /// </summary>
                [NameInMap("timestampEndMs")]
                [Validation(Required=false)]
                public long? TimestampEndMs { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>10000</para>
                /// </summary>
                [NameInMap("timestampStartMs")]
                [Validation(Required=false)]
                public long? TimestampStartMs { get; set; }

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
            /// <para>o1</para>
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

            [NameInMap("segments")]
            [Validation(Required=false)]
            public List<PageKanjianRecordProcessResponseBodyResultSegments> Segments { get; set; }
            public class PageKanjianRecordProcessResponseBodyResultSegments : TeaModel {
                [NameInMap("childEventIds")]
                [Validation(Required=false)]
                public List<string> ChildEventIds { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>check the shelf</para>
                /// </summary>
                [NameInMap("description")]
                [Validation(Required=false)]
                public string Description { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>shelf-area</para>
                /// </summary>
                [NameInMap("segmentArea")]
                [Validation(Required=false)]
                public string SegmentArea { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>seg0001</para>
                /// </summary>
                [NameInMap("segmentId")]
                [Validation(Required=false)]
                public string SegmentId { get; set; }

                [NameInMap("timeIntervals")]
                [Validation(Required=false)]
                public List<PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals> TimeIntervals { get; set; }
                public class PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals : TeaModel {
                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>60000</para>
                    /// </summary>
                    [NameInMap("endMs")]
                    [Validation(Required=false)]
                    public long? EndMs { get; set; }

                    /// <summary>
                    /// <b>Example:</b>
                    /// <para>0</para>
                    /// </summary>
                    [NameInMap("startMs")]
                    [Validation(Required=false)]
                    public long? StartMs { get; set; }

                }

            }

        }

    }

}
