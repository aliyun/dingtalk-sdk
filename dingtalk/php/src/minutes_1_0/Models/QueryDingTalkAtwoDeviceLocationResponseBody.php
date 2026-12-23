<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vminutes_1_0\Models;

use AlibabaCloud\Tea\Model;

class QueryDingTalkAtwoDeviceLocationResponseBody extends Model
{
    /**
     * @var string
     */
    public $formattedAddress;

    /**
     * @var string
     */
    public $latitude;

    /**
     * @var string
     */
    public $longitude;
    protected $_name = [
        'formattedAddress' => 'formattedAddress',
        'latitude' => 'latitude',
        'longitude' => 'longitude',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->formattedAddress) {
            $res['formattedAddress'] = $this->formattedAddress;
        }
        if (null !== $this->latitude) {
            $res['latitude'] = $this->latitude;
        }
        if (null !== $this->longitude) {
            $res['longitude'] = $this->longitude;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return QueryDingTalkAtwoDeviceLocationResponseBody
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['formattedAddress'])) {
            $model->formattedAddress = $map['formattedAddress'];
        }
        if (isset($map['latitude'])) {
            $model->latitude = $map['latitude'];
        }
        if (isset($map['longitude'])) {
            $model->longitude = $map['longitude'];
        }

        return $model;
    }
}
