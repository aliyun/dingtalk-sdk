// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkflashmeeting_1_0.models;

import com.aliyun.tea.*;

public class ListUserMeetingsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListUserMeetingsResponseBody body;

    public static ListUserMeetingsResponse build(java.util.Map<String, ?> map) throws Exception {
        ListUserMeetingsResponse self = new ListUserMeetingsResponse();
        return TeaModel.build(map, self);
    }

    public ListUserMeetingsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListUserMeetingsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListUserMeetingsResponse setBody(ListUserMeetingsResponseBody body) {
        this.body = body;
        return this;
    }
    public ListUserMeetingsResponseBody getBody() {
        return this.body;
    }

}
