// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class GetAudioTranscriptRequest extends TeaModel {
    @NameInMap("userId")
    public String userId;

    public static GetAudioTranscriptRequest build(java.util.Map<String, ?> map) throws Exception {
        GetAudioTranscriptRequest self = new GetAudioTranscriptRequest();
        return TeaModel.build(map, self);
    }

    public GetAudioTranscriptRequest setUserId(String userId) {
        this.userId = userId;
        return this;
    }
    public String getUserId() {
        return this.userId;
    }

}
