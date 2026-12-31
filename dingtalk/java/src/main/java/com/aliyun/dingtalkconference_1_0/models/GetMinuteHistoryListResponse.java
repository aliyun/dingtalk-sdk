// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetMinuteHistoryListResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetMinuteHistoryListResponseBody body;

    public static GetMinuteHistoryListResponse build(java.util.Map<String, ?> map) throws Exception {
        GetMinuteHistoryListResponse self = new GetMinuteHistoryListResponse();
        return TeaModel.build(map, self);
    }

    public GetMinuteHistoryListResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetMinuteHistoryListResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetMinuteHistoryListResponse setBody(GetMinuteHistoryListResponseBody body) {
        this.body = body;
        return this;
    }
    public GetMinuteHistoryListResponseBody getBody() {
        return this.body;
    }

}
