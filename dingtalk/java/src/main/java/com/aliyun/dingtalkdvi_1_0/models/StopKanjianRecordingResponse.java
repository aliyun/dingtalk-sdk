// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class StopKanjianRecordingResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public StopKanjianRecordingResponseBody body;

    public static StopKanjianRecordingResponse build(java.util.Map<String, ?> map) throws Exception {
        StopKanjianRecordingResponse self = new StopKanjianRecordingResponse();
        return TeaModel.build(map, self);
    }

    public StopKanjianRecordingResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public StopKanjianRecordingResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public StopKanjianRecordingResponse setBody(StopKanjianRecordingResponseBody body) {
        this.body = body;
        return this;
    }
    public StopKanjianRecordingResponseBody getBody() {
        return this.body;
    }

}
