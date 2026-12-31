// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkconference_1_0.Models
{
    public class GetAccountConcurrentDetailResponseBody : TeaModel {
        [NameInMap("list")]
        [Validation(Required=false)]
        public List<GetAccountConcurrentDetailResponseBodyList> List { get; set; }
        public class GetAccountConcurrentDetailResponseBodyList : TeaModel {
            [NameInMap("capacity")]
            [Validation(Required=false)]
            public string Capacity { get; set; }

            [NameInMap("conferenceId")]
            [Validation(Required=false)]
            public string ConferenceId { get; set; }

            [NameInMap("creator")]
            [Validation(Required=false)]
            public string Creator { get; set; }

            [NameInMap("creatorName")]
            [Validation(Required=false)]
            public string CreatorName { get; set; }

            [NameInMap("deptName")]
            [Validation(Required=false)]
            public string DeptName { get; set; }

            [NameInMap("endTime")]
            [Validation(Required=false)]
            public string EndTime { get; set; }

            [NameInMap("freeType")]
            [Validation(Required=false)]
            public string FreeType { get; set; }

            [NameInMap("peakMemberCount")]
            [Validation(Required=false)]
            public string PeakMemberCount { get; set; }

            [NameInMap("roomCode")]
            [Validation(Required=false)]
            public string RoomCode { get; set; }

            [NameInMap("startTime")]
            [Validation(Required=false)]
            public string StartTime { get; set; }

            [NameInMap("timeLength")]
            [Validation(Required=false)]
            public string TimeLength { get; set; }

            [NameInMap("title")]
            [Validation(Required=false)]
            public string Title { get; set; }

            [NameInMap("totalMemberCount")]
            [Validation(Required=false)]
            public string TotalMemberCount { get; set; }

            [NameInMap("userCount")]
            [Validation(Required=false)]
            public string UserCount { get; set; }

        }

        [NameInMap("maxResults")]
        [Validation(Required=false)]
        public int? MaxResults { get; set; }

        [NameInMap("nextToken")]
        [Validation(Required=false)]
        public string NextToken { get; set; }

    }

}
