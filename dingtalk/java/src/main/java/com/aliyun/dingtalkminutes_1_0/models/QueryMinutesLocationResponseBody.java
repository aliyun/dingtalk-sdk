// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class QueryMinutesLocationResponseBody extends TeaModel {
    @NameInMap("formattedAddress")
    public String formattedAddress;

    @NameInMap("latitude")
    public String latitude;

    @NameInMap("longitude")
    public String longitude;

    public static QueryMinutesLocationResponseBody build(java.util.Map<String, ?> map) throws Exception {
        QueryMinutesLocationResponseBody self = new QueryMinutesLocationResponseBody();
        return TeaModel.build(map, self);
    }

    public QueryMinutesLocationResponseBody setFormattedAddress(String formattedAddress) {
        this.formattedAddress = formattedAddress;
        return this;
    }
    public String getFormattedAddress() {
        return this.formattedAddress;
    }

    public QueryMinutesLocationResponseBody setLatitude(String latitude) {
        this.latitude = latitude;
        return this;
    }
    public String getLatitude() {
        return this.latitude;
    }

    public QueryMinutesLocationResponseBody setLongitude(String longitude) {
        this.longitude = longitude;
        return this;
    }
    public String getLongitude() {
        return this.longitude;
    }

}
